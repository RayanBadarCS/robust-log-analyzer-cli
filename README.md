# Robust Log Analyzer CLI

A resilient Python-based command-line log analysis tool designed to process large and inconsistent server log files while gracefully handling malformed data, mixed formats, and unexpected input.

The analyzer generates operational insights such as status code distributions, top IP addresses, slowest endpoints, and malformed log statistics without crashing on corrupted entries.

---

## Quick start

Use Python 3.11 or newer. The CLI uses Rich for its terminal tables.

```bash
git clone https://github.com/RayanBadarCS/robust-log-analyzer-cli.git
cd robust-log-analyzer-cli
python -m venv .venv
```

**Windows (PowerShell)**

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py sample_logs/quickstart.log
```

**Linux or macOS**

```bash
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py sample_logs/quickstart.log
```

The [sample](sample_logs/quickstart.log) contains plain-text and JSON entries plus one incomplete line. The report should show **4 total, 3 valid, and 1 malformed** line. `/api/status` averages **120.00 ms** across two requests.

Keep the same Python executable to analyze another file. For example, after activating the virtual environment, run `python main.py path/to/server.log`. Add `--plain` to print the same analysis as plain text for piping or log archival, for example `python main.py path/to/server.log --plain`.

## Run the tests

Run the regression suite from the repository root:

```bash
python -m unittest discover -s tests -p "test_*.py"
```

The same suite runs automatically in GitHub Actions for pushes to `main` and pull requests targeting `main`.

## Generate a larger sample

Run `python scripts/generate_logs.py` from the repository root with your virtual environment active. This overwrites `sample_logs/sample.log` with 1,000 generated entries. Analyze that file with `python main.py sample_logs/sample.log`.

## Features

- Parses traditional server log formats
- Supports JSON-formatted log entries
- Handles multiple timestamp formats:
  - ISO 8601
  - Slash-separated dates
  - Textual month formats
  - Unix epoch timestamps
- Normalizes response times:
  - `142ms`
  - `0.142s`
  - raw numeric values
- Gracefully skips malformed or partial log entries
- Tracks malformed/anomalous lines separately
- Processes mixed-format log files safely
- Generates operational summaries and endpoint statistics
- Uses rich terminal tables for clean CLI output

---

## Sample Output

![CLI Output](assets/image.png)

---

## Project Structure

```text
robust-log-analyzer-cli/
│
├── analyzer/
│   ├── __init__.py
│   ├── analyzer.py
│   ├── models.py
│   ├── parser.py
│   └── utils.py
│
├── assets/
│   └── image.png
│
├── scripts/
│   └── generate_logs.py
│
├── sample_logs/
│   ├── quickstart.log
│   └── sample.log
│
├── main.py
├── README.md
├── ANSWERS.md
├── requirements.txt
└── .gitignore
```

---

## Example Analysis Performed

The analyzer reports:

- Total processed lines
- Valid entries
- Malformed entries
- Status code distribution
- Most frequent IP addresses
- Slowest endpoints by average response time

---

## Design Philosophy

This project prioritizes resilience and graceful degradation over strict assumptions about log structure.

Real-world logs are often inconsistent due to:
- malformed writes
- partial stack traces
- mixed logging systems
- changing formats over time

Instead of crashing or silently discarding invalid data, the analyzer:
- continues processing safely
- tracks malformed lines explicitly
- surfaces anomalies in the final report

---

## Technologies Used

- Python 3
- Rich (terminal formatting)
- argparse
- regex
- dataclasses
- collections

---

## Notes

This project was intentionally implemented as a lightweight CLI application to focus on:
- robust parsing
- malformed input handling
- operational analysis
- maintainable architecture

rather than unnecessary frontend or infrastructure complexity.
