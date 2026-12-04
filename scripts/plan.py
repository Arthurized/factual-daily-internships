"""Something useful. Probably..."""
import random
import re
import subprocess
from datetime import datetime, timezone

BOT_EMAIL = "219266778+Arthurized@users.noreply.github.com"
BOT_MESSAGE = re.compile(r"^(Add internship: |Add fact$)")

# Today's total (1-20, weight 1/k) comes from the date, so every run that day
# agrees on it. GitHub often starts only one or two scheduled runs a day, so the
# first run makes all of today's commits (spread over the next hours, see
# offsets.py); later runs find them done and print 0.
now = datetime.now(timezone.utc)
today = now.date().isoformat()
rng = random.Random("daily-log-" + today)

counts = range(1, 21)
total = rng.choices(counts, weights=[1 / k for k in counts])[0]

log = subprocess.run(
    ["git", "log", f"--since={today}T00:00:00Z", f"--author={BOT_EMAIL}", "--format=%s"],
    capture_output=True, text=True, check=True,
).stdout.splitlines()
done = sum(1 for s in log if BOT_MESSAGE.match(s))

print(max(0, total - done))
