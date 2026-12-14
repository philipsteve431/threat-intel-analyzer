"""Log file checker and IPv4 address extractor."""

import argparse
import re
import sys
from pathlib import Path

IPV4_PATTERN = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for the log analyzer."""
    parser = argparse.ArgumentParser(
        description="Check that a target log file exists and extract unique IPv4 addresses."
    )
    parser.add_argument(
        "--file",
        required=True,
        type=Path,
        help="Path to the log file (e.g., /var/log/auth.log).",
    )
    return parser.parse_args()


def extract_ips(file_path: Path | str) -> set[str]:
    """Read a file line by line and return a set of unique IPv4 address matches."""
    unique_ips: set[str] = set()
    path = Path(file_path)

    with path.open("r", encoding="utf-8", errors="replace") as log_file:
        for line in log_file:
            matches = IPV4_PATTERN.findall(line)
            unique_ips.update(matches)

    return unique_ips


def main() -> int:
    """Validate the log file path, extract unique IPs, and print results."""
    args = parse_args()
    log_path: Path = args.file

    if not log_path.is_file():
        print(f"Error: File not found: {log_path}", file=sys.stderr)
        return 1

    print("File found. Ready to analyze.")

    unique_ips = extract_ips(log_path)
    print(f"Total unique IPv4 addresses found: {len(unique_ips)}")
    for ip in sorted(unique_ips):
        print(ip)

    return 0


if __name__ == "__main__":
    sys.exit(main())
