# Cybersecurity Learning Notes

My learning journey in cybersecurity: notes, cheat sheets, and small defensive tools.

> **Disclaimer:** For educational purposes only. Use these tools and commands only on systems you own or have explicit permission to test.

## Contents

| Folder | What's inside |
|---|---|
| `cheatsheets/` | Linux, Nmap, ports, Wireshark filters, CIA triad, OWASP |
| `tools/` | Small Python tools |
| `sample-data/` | Fake log files for practice (all IPs are reserved documentation addresses) |

---

## Tool: SSH Log Analyzer

### What it does

When someone tries to guess a password on an SSH server (a brute-force attack), the server records every failed attempt in its log file. This tool reads that log and answers three questions:

1. Which IP addresses failed to log in the most?
2. Which usernames were attacked the most?
3. Did any suspicious IP eventually **succeed** in logging in?

### Requirements

- Python 3.8 or newer (no extra libraries needed)

### How to run it

From the project folder:

```bash
python tools/log_analyzer.py sample-data/auth.log
```

On Windows, use backslashes and `py` if `python` is not recognized:

```
py tools\log_analyzer.py sample-data\auth.log
```

Options:

| Option | Meaning | Default |
|---|---|---|
| `--threshold N` | Flag an IP after N failed attempts | 5 |

### Example output

Command used:

```
python tools/log_analyzer.py sample-data/auth.log --threshold 3
```

Result:

```
Total failed logins: 11
Unique IPs with failures: 2

Top IPs by failed attempts:
  203.0.113.45     8  <-- SUSPICIOUS
  198.51.100.7     3  <-- SUSPICIOUS

Most targeted usernames:
  alice            3
  root             2
  admin            2
  test             1
  oracle           1

WARNING: successful login from an IP with many failures:
  user=alice ip=198.51.100.7
  user=root ip=203.0.113.45
```

### How to read the output

**Summary lines**
- `Total failed logins: 11` is the number of failed password attempts found in the log.
- `Unique IPs with failures: 2` is how many different addresses those failures came from.

**Top IPs by failed attempts**
- Lists the IPs with the most failures, highest first.
- `<-- SUSPICIOUS` appears when an IP reaches the threshold (3 in this run).
- `203.0.113.45` failed 8 times. That is a strong sign of password guessing.
- `198.51.100.7` failed only 3 times. It is flagged here only because the threshold was lowered to 3. In the log it looks like a normal user who mistyped a password and then logged in correctly.

**Most targeted usernames**
- Shows which accounts attackers tried to break into.
- `root` and `admin` are guessed most often because they exist on many systems.
- Seeing `test`, `oracle`, and `ubuntu` shows the attacker is trying common default names.

**WARNING: successful login from an IP with many failures**
- This is the most important part of the report.
- It means an IP that failed many times later got in.
- `user=root ip=203.0.113.45` means the 8-time failer eventually logged in as `root`. A real security team would investigate this first: check what that session did, reset the password, and block the IP.
- `user=alice ip=198.51.100.7` is a false alarm caused by the low threshold.

### Why the threshold matters

| Threshold | Effect |
|---|---|
| Too low (like 3) | Catches more attacks but also flags normal users who mistype |
| Too high (like 20) | Fewer false alarms but may miss slow attackers |

The default of 5 is a reasonable starting point. Run the tool with different values and compare the results.

### How it works (short version)

1. Opens the log file and reads it line by line.
2. Uses a regular expression to find lines like `Failed password for ... from <IP>`.
3. Counts failures per IP and per username using Python's `Counter`.
4. Finds `Accepted password` lines and checks whether the IP was already flagged.
5. Prints the report.

### What I learned

- How failed and successful SSH logins appear in `auth.log`
- How to extract data from text using regular expressions
- Why many failures followed by a success from the same IP is a red flag
- How a threshold trades off false alarms against missed attacks

### Ideas to improve

- [ ] Add time-window detection (for example, 5 failures within 1 minute)
- [ ] Export results to CSV
- [ ] Support web server access logs
- [ ] Add unit tests

---

## Cheat sheet

See [`cheatsheets/security-cheatsheet.md`](cheatsheets/security-cheatsheet.md).

## License

MIT
