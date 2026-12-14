"""Log file checker and entry point for log analysis."""

import argparse
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for the log analyzer."""
    parser = argparse.ArgumentParser(
        description="Check that a target log file exists before analysis."
    )
    parser.add_argument(
        "--file",
        required=True,
        type=Path,
        help="Path to the log file (e.g., /var/log/auth.log).",
    )
    return parser.parse_args()


def main() -> int:
    """Validate the log file path and report readiness."""
    args = parse_args()
    log_path: Path = args.file

    if not log_path.is_file():
        print(f"Error: File not found: {log_path}", file=sys.stderr)
        return 1

    print("File found. Ready to analyze.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
