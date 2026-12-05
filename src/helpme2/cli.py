"""Command-line interface for the helpme2 application."""


from __future__ import annotations

import argparse
import sys

from helpme2.core import greet, process_data
from helpme2.models import User


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="helpme2", description="helpme2 CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_greet = sub.add_parser("greet", help="Print a greeting")
    p_greet.add_argument("--name", default="World", help="Name to greet")
    p_greet.add_argument("--prefix", default="APP", help="Prefix to use")
    p_greet.add_argument("--disable", action="store_true", help="Disable greetings")

    p_user = sub.add_parser("user", help="Create and show a user")
    p_user.add_argument("--name", required=True, help="User name")
    p_user.add_argument("--email", required=True, help="User email")

    p_data = sub.add_parser("data", help="Process data")
    p_data.add_argument("items", nargs="+", help="Items to process")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "greet":
        from helpme2.core import Config
        cfg = Config(prefix=args.prefix, enabled=not args.disable)
        print(greet(args.name, cfg))
    elif args.command == "user":
        user = User(name=args.name, email=args.email)
        print(f"User: {user.name} <{user.email}> active={user.is_active()}")
    elif args.command == "data":
        from helpme2.core import Config
        cfg = Config()
        result = process_data(args.items, cfg)
        print(result.summary())
    else:
        parser.error("Unknown command")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
