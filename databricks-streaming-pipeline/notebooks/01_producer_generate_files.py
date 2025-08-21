
# Databricks notebook source
# MAGIC %md
# MAGIC # 01_producer_generate_files — Simulate live events
# MAGIC Writes small JSON files into the landing folder to simulate streaming.

# COMMAND ----------

import json, time, uuid, random, datetime

try:
    dbutils  # type: ignore
except NameError:
    class Dummy:
        class FS:
            def put(self, path, data, overwrite=False):
                import os
                if path.startswith("dbfs:/"):
                    path = path.replace("dbfs:/", "/dbfs/")
                os.makedirs(os.path.dirname(path), exist_ok=True)
                mode = "w" if overwrite else "x"
                with open(path, mode) as f:
                    f.write(data)
        fs = FS()
    dbutils = Dummy()

# Configure
LANDING = "dbfs:/FileStore/streaming_demo/landing"
USERS = [f"u{i}" for i in range(1, 6)]
EVENTS = ["click", "view", "purchase"]
EVENTS_PER_FILE = 50
TOTAL_FILES = 20
SLEEP_SEC = 1

def one_file_json_lines(n=EVENTS_PER_FILE):
    lines = []
    now = datetime.datetime.utcnow()
    for _ in range(n):
        payload = {
            "user_id": random.choice(USERS),
            "event": random.choice(EVENTS),
            "timestamp": now.isoformat(sep=" ", timespec="seconds")
        }
        lines.append(json.dumps(payload))
    return "\n".join(lines)

for i in range(TOTAL_FILES):
    fname = f"events_{int(time.time())}_{uuid.uuid4().hex}.json"
    path = f"{LANDING}/{fname}"
    data = one_file_json_lines()
    dbutils.fs.put(path, data, overwrite=False)
    print(f"Wrote {path}")
    time.sleep(SLEEP_SEC)

print("Done generating files.")
