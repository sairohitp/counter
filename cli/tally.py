"""Terminal version of the tally counter. Run: python3 cli/tally.py"""
import sys


def apply(count: int, command: str, step: int = 1) -> int:
    if command == "+":
        return count + step
    if command == "-":
        return count - step
    if command == "0":
        return 0
    raise ValueError(f"unknown command: {command!r}")


def main() -> None:
    count = 0
    print("Commands: + (increase), - (decrease), 0 (reset), q (quit)")
    for line in sys.stdin:
        cmd = line.strip()
        if cmd == "q":
            break
        try:
            count = apply(count, cmd)
        except ValueError as err:
            print(err)
            continue
        print(count)


if __name__ == "__main__":
    main()
