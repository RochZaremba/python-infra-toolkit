import argparse
import shutil
import os
def calculate_usage_precent(used:int,total:int):
    return round((used/total)*100,  2)

def get_disk_usage_report(path,warning,critical):
    pass

def curent_dir() -> str:
    return os.getcwd()

def parse_args() ->argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Simple program to check disc status"
    )
    parser.add_argument(
        "-t","--test",
        action="store_true",
        help="starts tests"
    )
    parser.add_argument(
        "--path",
        type=str,
        help="put here path"
    )
    parser.add_argument(
        "--warning",
        type=float,
        help="set treash hold"
    )
    parser.add_argument(
        "--critical",
        type=float,
        help="set critical treashhold"
    )
    parser.add_argument(
        "--output",
        type=str,
        default=curent_dir(),
        help="set aditional output defult is curent dir"
    )
    return parser.parse_args()

def main() -> None:
    args = parse_args()
    try:
        report = get_disk_usage_report(args.path,args.warning,args.critical)
    except() as exc:
        raise SystemExit(1) from exc
if __name__ == "__main__":
    main()
"""
if args.path:

    print(f"-> Otrzymano ścieżkę: {args.path}")
    print(shutil.disk_usage(args.path))
else:
    print("-> Nie podano żadnej ścieżki.")

if args.test:
    print("-> Tryb testowy włączony.")
"""
