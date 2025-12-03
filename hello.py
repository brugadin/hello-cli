"""Simple CLI that greets users."""

from __future__ import annotations

import argparse


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Say hello with style.")
    parser.add_argument("--name", "-n", default="world", help="Name to greet.")
    parser.add_argument("--times", "-t", type=int, default=1, help="How many greetings to print.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    for _ in range(max(1, args.times)):
        print(f"Hello, {args.name}!")


if __name__ == "__main__":
    main()
