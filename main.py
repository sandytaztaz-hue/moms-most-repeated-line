#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — entry for make.fun.

One line, at most 200 characters: the sentence my mom repeats most often.
"""

LINE = "Jangan makan di kamar, Nak \u2014 nanti semutnya pindah rumah ke kamarmu, terus yang usir siapa?"


def main() -> None:
    # The competition caps the line at 200 characters; fail loudly if
    # anyone ever edits the line past the limit.
    assert len(LINE) <= 200, f"line is {len(LINE)} chars, over the 200 limit"
    print(LINE)


if __name__ == "__main__":
    main()
