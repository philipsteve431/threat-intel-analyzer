"""Log file checker, IPv4 extractor, and geolocation/ISP lookup utility."""

import argparse
import json
import re
import sys
from pathlib import Path

import requests

IPV4_PATTERN = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
IP_API_URL = "http://ip-api.com/json/{ip_address}"


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for the log analyzer."""
    parser = argparse.ArgumentParser(
        description=(
            "Check that a target log file exists, extract unique IPv4 addresses, "
            "and look up country and ISP information."
        )
    )
    parser.add_argument(
        "--file",
        required=True,
        type=Path,
        help="Path to the log file (e.g., /var/log/auth.log).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output results as a formatted JSON list of objects.",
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


def get_ip_info(ip_address: str) -> dict[str, str]:
    """Query ip-api.com for an IP address and return its country and ISP."""
    url = IP_API_URL.format(ip_address=ip_address)
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()

        if data.get("status") != "success":
            reason = data.get("message", "Lookup failed")
            return {
                "country": f"Unknown ({reason})",
                "isp": f"Unknown ({reason})",
            }

        return {
            "country": data.get("country") or "Unknown",
            "isp": data.get("isp") or "Unknown",
        }
    except requests.RequestException as exc:
        return {
            "country": f"Error ({exc.__class__.__name__})",
            "isp": f"Error ({exc.__class__.__name__})",
        }
    except ValueError:
        return {
            "country": "Error (Invalid JSON)",
            "isp": "Error (Invalid JSON)",
        }


def main() -> int:
    """Validate the log file path, extract unique IPs, and display IP details."""
    args = parse_args()
    log_path: Path = args.file

    if not log_path.is_file():
        print(f"Error: File not found: {log_path}", file=sys.stderr)
        return 1

    unique_ips = extract_ips(log_path)
    sorted_ips = sorted(unique_ips)

    if args.json:
        results = []
        for ip in sorted_ips:
            info = get_ip_info(ip)
            results.append(
                {
                    "ip": ip,
                    "country": info["country"],
                    "isp": info["isp"],
                }
            )
        print(json.dumps(results, indent=2))
        return 0

    print("File found. Ready to analyze.")
    print(f"Total unique IPv4 addresses found: {len(sorted_ips)}\n")

    for ip in sorted_ips:
        info = get_ip_info(ip)
        print(f"IP: {ip:<15} | Country: {info['country']:<20} | ISP: {info['isp']}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
