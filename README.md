# MP060: Ping Log Latency and Loss Analyser

A Python script for analysing ICMP ping logs across daytime and nighttime datasets as part of the **FEE 3131 Network Performance** module (University of Nairobi).

## Repository Structure

* **`mp060_ping_analyser.py`** — Main Python script that parses the ping logs and calculates total packets, successful/lost packets, packet loss percentage, mean/min/max latency, and jitter.
* **`data/`** — Raw ICMP ping log datasets (`ping_log.txt` and `ping_log_day.txt`).
* **`results/`** — Generated latency/loss plots and the final PDF report.
* **`AI_USE.md`** — Disclosure of AI tools used during development and debugging (including Gemini Helium in VS Code).

## How to Run

### Locally (Python 3)
1. Clone the repository:
   ```bash
   git clone [https://github.com/choldd1/mp_060_ping_analyser.git](https://github.com/choldd1/mp_060_ping_analyser.git)
   cd mp_060_ping_analyser
