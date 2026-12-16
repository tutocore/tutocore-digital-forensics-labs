"""Normalize timezone-aware synthetic event records and sort by UTC."""
import argparse
import csv
from datetime import datetime, timezone

def timeline(path):
    events = []
    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        required = {"timestamp", "event_id", "description"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Missing event columns.")
        for row in reader:
            timestamp = datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
            if timestamp.tzinfo is None:
                raise ValueError(f"Missing timezone on line {reader.line_num}")
            events.append((timestamp.astimezone(timezone.utc), row["event_id"], row["description"]))
    return sorted(events, key=lambda event: event[0])

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    args = parser.parse_args()
    try:
        for stamp, event_id, description in timeline(args.file):
            print(f"{stamp.isoformat()} | {event_id} | {description}")
    except (OSError, ValueError, TypeError, AttributeError) as error:
        parser.exit(1, f"{error}\n")
