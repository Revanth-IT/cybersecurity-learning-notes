# Security Cheat Sheet

> Educational use only. Run scans and tests only on systems you own or have written permission to test.

## Linux basics

| Command | What it does |
|---|---|
| `ls -la` | List files, including hidden, with permissions |
| `cd <dir>` | Change directory |
| `pwd` | Show current directory |
| `cat <file>` | Print a file |
| `less <file>` | Scroll through a file |
| `grep "text" <file>` | Search inside a file |
| `grep -r "text" .` | Search recursively |
| `find / -name "*.log"` | Find files by name |
| `head` / `tail -f <file>` | Start of a file / follow a log live |
| `chmod 600 <file>` | Make file readable/writable by owner only |
| `chown user:group <file>` | Change file owner |
| `whoami` / `id` | Show current user and groups |
| `sudo <cmd>` | Run a command as admin |
| `ps aux` | List running processes |
| `ss -tulpn` | Show listening ports and the programs using them |
| `ip a` | Show network interfaces and IPs |
| `ping <host>` | Test connectivity |
| `sha256sum <file>` | Compute a file hash |

## Useful log locations (Debian/Ubuntu)

| File | Contains |
|---|---|
| `/var/log/auth.log` | Logins, sudo, SSH activity |
| `/var/log/syslog` | General system messages |
| `/var/log/apache2/access.log` | Web server requests |
| `journalctl -u ssh` | SSH service logs (systemd) |

## Nmap (scan only your own systems or authorized labs)

| Command | What it does |
|---|---|
| `nmap <target>` | Scan the 1000 most common ports |
| `nmap -p 22,80,443 <target>` | Scan specific ports |
| `nmap -p- <target>` | Scan all 65535 ports |
| `nmap -sV <target>` | Detect service versions |
| `nmap -O <target>` | Guess the operating system |
| `nmap -sn 192.168.1.0/24` | Ping sweep: find live hosts on your network |
| `nmap -A <target>` | Aggressive scan: OS, versions, scripts |
| `nmap -oN out.txt <target>` | Save results to a file |

## Common ports

| Port | Service | Notes |
|---|---|---|
| 21 | FTP | Unencrypted, avoid |
| 22 | SSH | Secure remote login |
| 23 | Telnet | Unencrypted, avoid |
| 25 | SMTP | Sending email |
| 53 | DNS | Name resolution |
| 80 | HTTP | Web, unencrypted |
| 110 | POP3 | Email retrieval |
| 143 | IMAP | Email retrieval |
| 443 | HTTPS | Web, encrypted |
| 445 | SMB | Windows file sharing |
| 3306 | MySQL | Database |
| 3389 | RDP | Windows remote desktop |

## Wireshark display filters

| Filter | Shows |
|---|---|
| `ip.addr == 192.168.1.5` | Traffic to or from an IP |
| `tcp.port == 80` | Traffic on TCP port 80 |
| `http` | HTTP traffic |
| `dns` | DNS queries and replies |
| `tcp.flags.syn == 1 && tcp.flags.ack == 0` | New connection attempts (SYN) |
| `!(arp or icmp or dns)` | Hide noisy protocols |

## CIA triad

- **Confidentiality:** only authorized people can see the data (encryption, access control).
- **Integrity:** data is not altered without detection (hashing, signatures).
- **Availability:** systems are accessible when needed (backups, redundancy).

## OWASP Top 10 (quick list)

Broken Access Control, Cryptographic Failures, Injection, Insecure Design, Security Misconfiguration, Vulnerable and Outdated Components, Identification and Authentication Failures, Software and Data Integrity Failures, Security Logging and Monitoring Failures, Server-Side Request Forgery.

Check owasp.org/Top10 for the current edition.

## Password hygiene

- Use a password manager and long, unique passwords or passphrases.
- Turn on multi-factor authentication everywhere.
- Never reuse passwords across accounts.
