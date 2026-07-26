import argparse
import shutil
import os
def calculate_usage_precent(used:int,total:int):
    return round((used/total)*100,  2)

def get_disk_usage_report(path, warning, critical):
    """Return disk usage information and its threshold status."""
    path = path or "/"
    warning = 80.0 if warning is None else float(warning)
    critical = 90.0 if critical is None else float(critical)

    if not 0 <= warning < critical <= 100:
        raise ValueError(
            "Thresholds must satisfy: 0 <= warning < critical <= 100"
        )

    usage = shutil.disk_usage(path)
    usage_percent = calculate_usage_precent(usage.used, usage.total)

    if usage_percent >= critical:
        status = "CRITICAL"
    elif usage_percent >= warning:
        status = "WARNING"
    else:
        status = "OK"

    return {
        "path": os.path.abspath(path),
        "total": usage.total,
        "used": usage.used,
        "free": usage.free,
        "usage_percent": usage_percent,
        "status": status,
    }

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
        report = get_disk_usage_report(
            args.path,
            args.warning,
            args.critical,
        )
        print(report)
    except (OSError, ValueError) as exc:
        raise SystemExit(f"Error: {exc}") from exc
if __name__ == "__main__":
    main()
