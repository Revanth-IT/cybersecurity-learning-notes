#!/usr/bin/env python3
"""
Basic SSH log analyzer.

Reads a Linux auth log, counts failed login attempts per IP address,
and flags IPs that go over a threshold (possible brute-force attempts).

For educational and defensive use only. Analyze logs from systems you own
or have permission to review.

Usage:
    python tools/log_analyzer.py sample-data/auth.log
    python tools/log_analyzer.py sample-data/auth.log --threshold 3
"""

import argparse
import re
import sys
from collections import Counter

# Matches lines like:
# Failed password for invalid user admin from 203.0.113.5 port 52144 ssh2
# Failed password for root from 203.0.113.5 port 52144 ssh2
FAILED_PATTERN = re.compile(
    r"Failed password for (?:invalid user )?(?P<user>\S+) from (?P<ip>\d{1,3}(?:\.\d{1,3}){3})"
)
SUCCESS_PATTERN = re.compile(
    r"Accepted (?:password|publickey) for (?P<user>\S+) from (?P<ip>\d{1,3}(?:\.\d{1,3}){3})"
)


def analyze(path):
    failed_by_ip = Counter()
    users_tried = Counter()
    successes = []

    with open(path, "r", errors="ignore") as f:
        for line in f:
            failed = FAILED_PATTERN.search(line)
            if failed:
                failed_by_ip[failed.group("ip")] += 1
                users_tried[failed.group("user")] += 1
                continue
            ok = SUCCESS_PATTERN.search(line)
            if ok:
                successes.append((ok.group("user"), ok.group("ip")))

    return failed_by_ip, users_tried, successes


def main():
    parser = argparse.ArgumentParser(description="Basic SSH log analyzer")
    parser.add_argument("logfile", help="path to an auth log file")
    parser.add_argument("--threshold", type=int, default=5,
                        help="failed attempts before an IP is flagged (default: 5)")
    args = parser.parse_args()

    try:
        failed_by_ip, users_tried, successes = analyze(args.logfile)
    except FileNotFoundError:
        sys.exit(f"File not found: {args.logfile}")

    print(f"Total failed logins: {sum(failed_by_ip.values())}")
    print(f"Unique IPs with failures: {len(failed_by_ip)}\n")

    print("Top IPs by failed attempts:")
    for ip, count in failed_by_ip.most_common(5):
        flag = "  <-- SUSPICIOUS" if count >= args.threshold else ""
        print(f"  {ip:<16} {count}{flag}")

    print("\nMost targeted usernames:")
    for user, count in users_tried.most_common(5):
        print(f"  {user:<16} {count}")

    # A success from an IP that also had many failures is worth investigating.
    flagged = {ip for ip, c in failed_by_ip.items() if c >= args.threshold}
    risky = [(u, ip) for u, ip in successes if ip in flagged]
    if risky:
        print("\nWARNING: successful login from an IP with many failures:")
        for user, ip in risky:
            print(f"  user={user} ip={ip}")


if __name__ == "__main__":
    main()
