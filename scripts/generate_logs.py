
import csv
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

random.seed(42)

base_time = datetime.now(timezone.utc) - timedelta(hours=2)

users = [
    "jsmith",
    "apatel",
    "mchen",
    "rwilliams",
    "admin"
]

hosts = [
    "web-server-01",
    "file-server-01",
    "workstation-01"
]

events = []

def add_event(timestamp, user, ip, host, action, event_type):
    events.append({
        "timestamp": timestamp.isoformat(),
        "user": user,
        "src_ip": ip,
        "dest_host": host,
        "action": action,
        "event_type": event_type
    })

# Generate normal employee activity
for i in range(500):
    add_event(
        base_time + timedelta(seconds=i * 10),
        random.choice(users),
        f"10.0.0.{random.randint(10, 50)}",
        random.choice(hosts),
        random.choices(
            ["success", "failure"],
            weights=[95, 5]
        )[0],
        "authentication"
    )

# Generate simulated suspicious authentication events
incident_time = base_time + timedelta(minutes=30)

for i in range(15):
    add_event(
        incident_time + timedelta(seconds=i * 10),
        "admin",
        "203.0.113.45",
        "web-server-01",
        "failure",
        "authentication"
    )

# Simulated successful authentication
add_event(
    incident_time + timedelta(seconds=160),
    "admin",
    "203.0.113.45",
    "web-server-01",
    "success",
    "authentication"
)

# Simulated privileged activity
add_event(
    incident_time + timedelta(seconds=190),
    "admin",
    "203.0.113.45",
    "web-server-01",
    "success",
    "privileged_command"
)

events.sort(key=lambda event: event["timestamp"])

output = Path(__file__).resolve().parent.parent
output = output / "logs" / "security_events.csv"
output.parent.mkdir(exist_ok=True)

with output.open("w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "timestamp",
            "user",
            "src_ip",
            "dest_host",
            "action",
            "event_type"
        ]
    )
    writer.writeheader()
    writer.writerows(events)

print(f"Generated {len(events)} security events.")
print(f"Saved to: {output}")
