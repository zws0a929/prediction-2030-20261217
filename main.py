"""The Funniest 2030 Prediction in One Line — entry program.

Revision note: gate checks (1-160 chars, single line) run before any
write, so a bad edit to the line fails loudly instead of at grading.

The joke
--------
By 2030 the machines will have quietly taken over the hard parts of
daily life: cars will steer themselves through traffic, and the
fridge will notice the milk is low and order more before anyone
opens the door. All of that progress, though, runs into the one
system no software update has ever fixed — office email etiquette.

Somewhere in 2030, a message meant for two hundred people will
still collect a cheerful reply-all that says nothing but "thanks!",
delivered to every inbox at once. The prediction is funny because
it is barely a prediction at all: the technology in the first half
is already arriving, and the human habit in the second half has
survived every inbox, every chat app, and every training session
so far. The future changes the cars and the kitchen, but not us.

What this program does
----------------------
It writes that single prediction, as one line of UTF-8 text
between 1 and 160 characters, to the output path given on the
command line, or to ``/output/entry.txt`` when no path is given.
It validates the line before writing and reads the file back
afterwards to confirm the bytes on disk match the entry exactly.
"""

import os
import sys

# The entry itself: one wholesome, plausible 2030 headline.
# Cars and fridges get smarter; reply-all survives everything.
ENTRY_LINE = (
    "By 2030, cars will drive themselves and fridges will order "
    "milk, but someone will still hit reply-all just to say 'thanks!'"
)

DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 160


def validate(line):
    """Check that ``line`` satisfies the competition gate.

    The gate asks for UTF-8 text of 1 to 160 characters on a
    single line. A blank or whitespace-only entry is rejected
    too, since it would read as no prediction at all.

    Raises:
        ValueError: if the line is empty, too long, spans more
            than one line, or contains only whitespace.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) < MIN_LENGTH:
        raise ValueError("entry is too short")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters; the limit is %d"
            % (len(line), MAX_LENGTH)
        )
    # Encoding must succeed so the file is valid UTF-8.
    line.encode("utf-8")
    return line


def write_entry(path):
    """Validate the entry and write it to ``path`` as UTF-8.

    Parent directories are created when needed, the file is made
    world-readable, and the result is read back and compared
    character for character so a silent write problem cannot
    slip through unnoticed.

    Returns:
        The validated entry line that was written.
    """
    line = validate(ENTRY_LINE)
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written.rstrip("\n") != line:
        raise IOError("read-back verification failed for %s" % path)
    return line


def main(argv=None):
    """Entry point: write the prediction and print it.

    An optional first argument overrides the output path, which
    is handy for local testing; without one, the competition
    default of ``/output/entry.txt`` is used.
    """
    args = sys.argv[1:] if argv is None else argv
    path = args[0] if args else DEFAULT_OUTPUT_PATH
    try:
        line = write_entry(path)
    except (ValueError, OSError) as error:
        print("error: %s" % error, file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
