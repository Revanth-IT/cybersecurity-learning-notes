# Cybersecurity Learning Notes

My learning journey in cybersecurity: notes, cheat sheets, and small defensive tools.

> **Disclaimer:** For educational purposes only. Use these tools and commands only on systems you own or have explicit permission to test.

## Contents

| Folder | What's inside |
|---|---|
| `cheatsheets/` | Linux, Nmap, ports, Wireshark filters, CIA triad, OWASP |
| `tools/` | Small Python tools |
| `sample-data/` | Fake log files for practice (all IPs are reserved documentation addresses) |

## Tool: SSH Log Analyzer

Parses a Linux auth log, counts failed SSH logins per IP, shows the most targeted usernames, and flags possible brute-force sources.

### Requirements
- Python 3.8+ (no extra libraries)

### Usage

```bash
python tools/log_analyzer.py sample-data/auth.log
python tools/log_analyzer.py sample-data/auth.log --threshold 3
```

### Example output

```
(paste your real output here after running it)
```

### What I learned
- How SSH failed-login entries look in `auth.log`
- Using regular expressions to extract data from logs
- Why many failures followed by a success is a red flag

### Ideas to improve
- [ ] Add time-window detection (e.g. 5 failures in 1 minute)
- [ ] Export results to CSV
- [ ] Support web server access logs
- [ ] Add unit tests

## Cheat sheet

See [`cheatsheets/security-cheatsheet.md`](cheatsheets/security-cheatsheet.md).

## License

MIT
