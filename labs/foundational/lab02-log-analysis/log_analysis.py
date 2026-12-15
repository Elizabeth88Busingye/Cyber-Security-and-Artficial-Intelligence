"""Lab 02 - Log analysis.

Generates a synthetic Linux-style SSH auth log (using reserved documentation IP
ranges from RFC 5737, so no real addresses), then analyses it:
  1. failed logins per source IP,
  2. targeted usernames,
  3. a simple detection: brute force followed by a successful login.

Run:  python log_analysis.py            (generates and analyses a log)
      python log_analysis.py my.log     (analyses an existing log you own)
"""
import random
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta

LINE_RE = re.compile(
    r"^(?P<ts>\w{3} +\d+ [\d:]{8}) \S+ sshd\[\d+\]: "
    r"(?P<result>Failed|Accepted) password for (?:invalid user )?(?P<user>\S+) "
    r"from (?P<ip>[\d.]+) port \d+"
)

NORMAL_USERS = ["alice", "bob", "carol", "deploy"]
OFFICE_IPS = ["192.0.2.10", "192.0.2.11", "192.0.2.12"]
ATTACKER_IP = "203.0.113.66"
SPRAY_IP = "198.51.100.23"


def fmt(ts: datetime) -> str:
    return ts.strftime("%b %d %H:%M:%S").replace(" 0", "  ", 1)


def line(ts, result, user, ip, invalid=False):
    pid = random.randint(1000, 9999)
    port = random.randint(30000, 65000)
    inv = "invalid user " if invalid else ""
    return f"{fmt(ts)} labhost sshd[{pid}]: {result} password for {inv}{user} from {ip} port {port} ssh2"


def generate_log(seed: int = 7) -> list[str]:
    random.seed(seed)
    start = datetime(2026, 3, 2, 8, 0, 0)
    events = []
    # Normal office activity, with the occasional typo.
    for _ in range(120):
        ts = start + timedelta(minutes=random.randint(0, 600))
        user, ip = random.choice(NORMAL_USERS), random.choice(OFFICE_IPS)
        if random.random() < 0.08:
            events.append((ts, line(ts, "Failed", user, ip)))
        ok_ts = ts + timedelta(seconds=5)
        events.append((ok_ts, line(ok_ts, "Accepted", user, ip)))
    # Password spraying: many usernames, few attempts each, no success.
    t = start + timedelta(hours=3)
    for user in ["admin", "root", "test", "oracle", "ubuntu", "guest", "pi", "support"]:
        t += timedelta(seconds=random.randint(20, 90))
        events.append((t, line(t, "Failed", user, SPRAY_IP, invalid=True)))
    # Brute force against one account, which eventually succeeds.
    t = start + timedelta(hours=6)
    for _ in range(25):
        t += timedelta(seconds=random.randint(2, 8))
        events.append((t, line(t, "Failed", "deploy", ATTACKER_IP)))
    t += timedelta(seconds=4)
    events.append((t, line(t, "Accepted", "deploy", ATTACKER_IP)))
    events.sort(key=lambda e: e[0])
    return [e[1] for e in events]


def parse(lines):
    for raw in lines:
        m = LINE_RE.match(raw)
        if m:
            d = m.groupdict()
            d["time"] = datetime.strptime("2026 " + d["ts"], "%Y %b %d %H:%M:%S")
            yield d


def detect_bruteforce_then_success(events, threshold=10, window=timedelta(minutes=5)):
    """Return IPs with >= threshold failures inside `window` followed by a success."""
    failures = defaultdict(list)
    alerts = []
    for e in events:
        if e["result"] == "Failed":
            failures[e["ip"]].append(e["time"])
        else:
            recent = [t for t in failures[e["ip"]] if e["time"] - t <= window]
            if len(recent) >= threshold:
                alerts.append((e["ip"], e["user"], len(recent), e["time"]))
    return alerts


def main() -> None:
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
    else:
        lines = generate_log()
        print(f"Generated {len(lines)} synthetic log lines. Sample:")
        for l in lines[:3]:
            print("  " + l)
        print()

    events = list(parse(lines))
    failed = [e for e in events if e["result"] == "Failed"]

    print("== Failed logins by source IP ==")
    for ip, n in Counter(e["ip"] for e in failed).most_common(5):
        print(f"  {ip:15} {n}")

    print("\n== Distinct usernames tried per source IP (spraying indicator) ==")
    users_by_ip = defaultdict(set)
    for e in failed:
        users_by_ip[e["ip"]].add(e["user"])
    for ip, users in sorted(users_by_ip.items(), key=lambda kv: -len(kv[1]))[:3]:
        print(f"  {ip:15} {len(users)} users: {', '.join(sorted(users))}")

    print("\n== ALERTS: brute force followed by success (ATT&CK T1110 -> T1078) ==")
    alerts = detect_bruteforce_then_success(events)
    if not alerts:
        print("  none")
    for ip, user, n, t in alerts:
        print(f"  [HIGH] {t:%H:%M:%S} {ip} logged in as '{user}' after {n} failures in 5 min")


if __name__ == "__main__":
    main()
