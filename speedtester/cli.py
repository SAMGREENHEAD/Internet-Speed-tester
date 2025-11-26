#!/usr/bin/env python3
"""Command-line interface for internet speed tester."""

import argparse
import time
from .tester import run_speed_test
from .storage import save_to_csv, save_to_json


def human_print(result: dict):
    """Pretty-print test results to the console."""
    print(f"[{result['timestamp']}] Server: {result['server']} ({result['sponsor']}, {result['country']})")
    print(f"  Ping:      {result['ping_ms']} ms")
    print(f"  Download:  {result['download_mbps']} Mbps ({result['download_bps']} bps)")
    print(f"  Upload:    {result['upload_mbps']} Mbps ({result['upload_bps']} bps)")


def parse_args():
    """CLI flags and options."""
    parser = argparse.ArgumentParser(description="Reliable Internet Speed Tester (CLI)")

    parser.add_argument('--count', '-c', type=int, default=1,
                        help='Number of speed tests to run')
    parser.add_argument('--runs', '-r', type=int, default=3,
                        help='Number of download/upload runs per test (for averaging)')
    parser.add_argument('--interval', '-i', type=int, default=0,
                        help='Seconds to wait between tests')
    parser.add_argument('--history', '-o', type=str, default=None,
                        help='Path to CSV file for saving results')
    parser.add_argument('--json', '-j', type=str, default=None,
                        help='Path to JSON-lines file for saving results')
    parser.add_argument('--silent', '-s', action='store_true',
                        help='Suppress console output')

    return parser.parse_args()


def main():
    args = parse_args()
    rows = []

    for i in range(args.count):
        result = run_speed_test(runs=args.runs)
        rows.append(result)

        if not args.silent:
            human_print(result)

        if i < args.count - 1 and args.interval > 0:
            time.sleep(args.interval)

    if args.history:
        save_to_csv(args.history, rows)
        print(f"Saved {len(rows)} result(s) to CSV: {args.history}")

    if args.json:
        save_to_json(args.json, rows)
        print(f"Saved {len(rows)} result(s) to JSON: {args.json}")


if __name__ == '__main__':
    main()
