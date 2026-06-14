import csv
import os

file_path = "data/energy_log.csv"

def init():
    if not os.path.exists("data"):
        os.makedirs("data")

    # ALWAYS overwrite file with correct header
    with open(file_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["time", "power", "energy", "cost", "alert"])


def log(data, alert):
    with open(file_path, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            data.get("time"),
            data.get("power"),
            data.get("energy"),
            data.get("cost"),
            alert
        ])