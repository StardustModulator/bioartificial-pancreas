"""Replay five public glucose traces. No clinical control or dosing output."""
import csv
import hashlib
import sys
import tempfile
from pathlib import Path
from urllib.request import urlopen

URL = ("https://raw.githubusercontent.com/cran/iglu/"
       "cfadbeff406fc7603c84ca3ba8dec85c8f6de177/data/example_data_5_subject.rda")
DIGEST = "1eeb7e14883faa78745ee141592f6b06d63613614c7ba29e947f4055535742de"


def compare_delay(times, values, steps, common=0):
    """Only consider uninterrupted runs of 5 minute intervals ± 30 seconds."""
    if steps < 1 or len(times) != len(values):
        raise ValueError("Invalid lag or unequal lengths")
    run = high = missed = falsely_high = 0
    errors = []
    for j in range(1, len(times)):
        run = run + 1 if 270 <= times[j] - times[j-1] <= 330 else 0
        if run < max(common, steps):
            continue
        now, old = values[j], values[j-steps]
        errors.append(abs(now - old))
        high += int(now > 180)
        missed += int(old <= 180 < now)
        falsely_high += int(now <= 180 < old)
    pairs = len(errors)
    if not pairs:
        raise ValueError("No contiguous pairs")
    return dict(pairs=pairs, mae=round(sum(errors)/pairs, 2),
                discordant_pct=round(100*(missed+falsely_high)/pairs, 2),
                current_high=high, missed_high=missed, stale_high=falsely_high)


def analyze(path, common=0):
    import pyreadr
    if hashlib.sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Unexpected dataset digest")
    frame = pyreadr.read_r(str(path))["example_data_5_subject"]
    if frame.isna().any().any() or frame.duplicated(["id", "time"]).any():
        raise ValueError("Missing entries or duplicate timestamps")
    for label, (_, group) in enumerate(frame.groupby("id", observed=True), 1):
        group = group.sort_values("time")
        t = (group.time - group.time.iloc[0]).dt.total_seconds().tolist()
        v = group.gl.tolist()
        for lag in (1, 3, 6):
            yield dict(trace=label, readings=len(v), mean=round(sum(v)/len(v), 1),
                       below70_pct=round(100*sum(a < 70 for a in v)/len(v), 2),
                       in_range_pct=round(100*sum(70 <= a <= 180 for a in v)/len(v), 2),
                       longest_gap_h=round(max(b-a for a, b in zip(t, t[1:]))/3600, 2),
                       lag_min=5*lag, **compare_delay(t, v, lag, common))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', nargs='?', type=Path)
    parser.add_argument('--matched', action='store_true')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        path = args.file or Path(folder) / "data.rda"
        if not args.file:
            with urlopen(URL, timeout=45) as response:
                path.write_bytes(response.read())
        rows = list(analyze(path, 6 if args.matched else 0))
    writer = csv.DictWriter(sys.stdout, fieldnames=rows[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
