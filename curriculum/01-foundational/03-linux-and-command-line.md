# Module 1.3 · Linux and the Command Line

## Learning objectives
- Navigate the filesystem and manage files from a shell.
- Read and change file permissions and ownership.
- Search and filter logs with `grep`, `awk`, `sort`, `uniq`.
- Explain where key security-relevant logs live.

## Core concepts

### Why Linux?
Most servers, cloud workloads, containers and security tools run on Linux. Being
comfortable in a terminal is a baseline skill for both security and ML engineering.

### Essential commands
| Task | Command |
|---|---|
| Where am I / what's here | `pwd`, `ls -la` |
| Move around | `cd /var/log` |
| Read files | `cat`, `less`, `head -n 20`, `tail -f` |
| Search inside files | `grep -i "failed" auth.log` |
| Find files | `find / -name "*.conf" 2>/dev/null` |
| Who am I / what can I do | `whoami`, `id`, `sudo -l` |
| Processes and network | `ps aux`, `top`, `ss -tulpn` |

### Permissions
`ls -l` shows something like `-rwxr-x---  alice  devs  script.sh`:
owner (`rwx`), group (`r-x`), others (`---`). Change with `chmod` and `chown`.
Security-relevant special cases:
- **SUID** binaries run with the file owner's privileges — a common privilege-escalation path when misconfigured.
- World-writable files (`chmod 777`) let anyone alter them — almost always a mistake.

Find SUID files: `find / -perm -4000 -type f 2>/dev/null`.

### Logs
| Log (Debian/Ubuntu paths) | Contains |
|---|---|
| `/var/log/auth.log` | Logins, `sudo`, SSH |
| `/var/log/syslog` | General system messages |
| `journalctl` | systemd journal (many modern distros) |
| Web server logs, e.g. `/var/log/nginx/access.log` | HTTP requests |

### Pipelines: the analyst's superpower
Count failed SSH logins by source IP:
```bash
grep "Failed password" /var/log/auth.log \
  | awk '{for(i=1;i<=NF;i++) if($i=="from") print $(i+1)}' \
  | sort | uniq -c | sort -rn | head
```
Each command does one small job; chained together they answer a real question.

## Exercises
1. Create a file, remove all permissions for "others", and verify with `ls -l`.
2. List SUID binaries on a lab VM and research what two of them do.
3. Complete [Lab 02 · Log analysis](../../labs/foundational/lab02-log-analysis/), which does the pipeline above in Python on a synthetic log.

## Check your understanding
1. What does `chmod 640 file` allow?
2. Why are SUID binaries interesting to an attacker?
3. Which log would you check to see who used `sudo`?

## Further reading
OverTheWire "Bandit" wargame and Linux courses in [practice platforms](../../resources/practice-tools-and-datasets.md).
