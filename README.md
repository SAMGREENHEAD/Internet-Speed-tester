# Speedtester CLI

A reliable and modular **command-line internet speed tester** built with Python.  
It measures **ping, download, and upload speeds**, logs results to **CSV or JSON**, and supports **multiple runs** for averaging to improve reliability.

---
## Features

- Automatically selects the **best nearby server** for accurate testing.
- Averages multiple download/upload runs for consistent results.
- Supports **customizable threads** for download/upload.
- Logs results to **CSV** and **JSON** for tracking over time.
- Simple CLI interface with flags for automation.
- Modular design with separate files for **CLI**, **tester**, **storage**, and **utils**.

---

## Installation

Requires Python 3.8+.

Clone the repository and install locally:

```bash
git clone https://github.com/SAMGREENHEAD/Internet-Speed-tester.git
cd speedtester
pip install --editable .
python -m speedtester.cli