import argparse
from idor_checker import build_report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple IDOR checker")

    parser.add_argument("-u", "--url", required=True, help="Base URL with parameter")
    parser.add_argument("-s", "--start", type=int, default=1, help="Start ID")
    parser.add_argument("-e", "--end", type=int, default=10, help="End ID")
    parser.add_argument("-o", "--output", help="Save in file")

    args = parser.parse_args()

    report = build_report(args.url, args.start, args.end)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(report)
        print(f"Saved to {args.output}")
    else:
        print(report)