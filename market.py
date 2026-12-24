"""Run from the repository root. The committed file is the daily price record."""
from pathlib import Path
from secrets import randbelow
from sys import argv
from tempfile import NamedTemporaryFile
from time import time

FEED = Path("prices.txt")
BANDS = ((100, 140), (200, 280), (300, 420))


def encode(rows):
    body = "".join("|".join(map(str, row)) + "\n" for row in rows)
    return f"CCM1|{rows[-1][0]}\n{body}".encode("ascii")


def update(today, check=False):
    data = FEED.read_bytes()
    lines = data.decode("ascii").splitlines()
    if len(lines) != 31:
        raise ValueError("Expected a header and 30 daily prices")
    rows = [tuple(map(int, line.split("|"))) for line in lines[1:]]
    last = rows[-1][0]
    if last < 29 or last > today or data.rstrip(b"\n") != encode(rows).rstrip(b"\n"):
        raise ValueError("Invalid market date, header or format")
    for day, row in enumerate(rows, last - 29):
        if len(row) != 4 or day != row[0]:
            raise ValueError("Invalid or missing daily entry")
        for price, (low, high) in zip(row[1:], BANDS):
            if not low <= price <= high:
                raise ValueError("Price outside allowed range")
    if last == today:
        return
    if check:
        raise ValueError("Stale market feed")

    for day in range(last + 1, today + 1):
        prices = tuple(low + randbelow(high - low + 1) for low, high in BANDS)
        rows = rows[1:] + [(day, *prices)]
    with NamedTemporaryFile(dir=FEED.parent, delete=False) as tmp:
        tmp.write(encode(rows))
    pending = Path(tmp.name)
    pending.chmod(0o644)
    pending.replace(FEED)


if __name__ == "__main__":
    if argv[1:] not in ([], ["--check"]):
        raise SystemExit("Usage: python3 market.py [--check]")
    update(int(time() // 86400), check=len(argv) > 1)
