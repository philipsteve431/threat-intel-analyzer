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

   ```

2. Set up a virtual environment and install dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. Run the tool against a log file:
   ```bash
   python3 analyzer.py --file /var/log/auth.log
   ```

4. Optional structured JSON output:
   ```bash
   python3 analyzer.py --file /var/log/auth.log --json
   ```

## AI-Assisted Development
This project was actively developed in a Kali Linux terminal using an AI coding assistant. The workflow involved generating Pythonic solutions, evaluating trade-offs (such as `pathlib` vs `os.path`, explicit HTTP timeouts, and graceful API error handling), testing edge cases in the terminal, and committing changes with semantic Git messages.

## Roadmap / Future Work
- [ ] Add unit tests using `pytest` or `unittest` for regex extraction and API mocking.
- [ ] Implement rate-limiting to respect the `ip-api.com` free tier limits.
- [ ] Integrate with `ufw` (Uncomplicated Firewall) to optionally block high-risk IPs.
