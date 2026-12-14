# Threat Intel Analyzer

A command-line interface (CLI) tool built in Python to parse Linux authentication logs (like `/var/log/auth.log`), extract unique IPv4 addresses, and query a public Threat Intelligence API to identify the geographic location and ISP of the connecting IPs.

## Features
- **Log Parsing**: Uses Regex to efficiently extract IPv4 addresses from large log files.
- **Deduplication**: Uses Python `set` to ensure unique IPs are only queried once.
- **API Integration**: Queries `ip-api.com` for real-time geolocation and ISP data.
- **Error Handling**: Gracefully handles missing files, network timeouts, and API rate limits.

## Tech Stack
- **Language**: Python 3
- **Libraries**: `argparse`, `re`, `pathlib`, `requests`
- **Tools**: Git, Kali Linux (VirtualBox)

## Installation & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/philipsteve431/threat-intel-analyzer.git
   cd threat-intel-analyzer
