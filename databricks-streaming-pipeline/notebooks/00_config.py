
# Databricks notebook source
# MAGIC %md
# MAGIC # 00_config — Setup paths and folders
# MAGIC This notebook initializes DBFS paths for landing, delta output, and checkpoints.

# COMMAND ----------

# If running on Databricks, dbutils is available. Otherwise, provide a shim.
try:
    dbutils  # type: ignore
except NameError:
    class Dummy:
        class FS:
            def mkdirs(self, path): print(f"[local] Would create: {path}")
        fs = FS()
    dbutils = Dummy()

INPUT_PATH = "dbfs:/FileStore/streaming_demo/landing"
OUTPUT_PATH = "dbfs:/FileStore/streaming_demo/delta"
CHECKPOINT_PATH = "dbfs:/FileStore/streaming_demo/checkpoints"

# Create folders
dbutils.fs.mkdirs(INPUT_PATH)
dbutils.fs.mkdirs(OUTPUT_PATH)
dbutils.fs.mkdirs(CHECKPOINT_PATH)

print("INPUT_PATH     :", INPUT_PATH)
print("OUTPUT_PATH    :", OUTPUT_PATH)
print("CHECKPOINT_PATH:", CHECKPOINT_PATH)
