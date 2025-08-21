
# Databricks notebook source
# MAGIC %md
# MAGIC # 10_stream_read_transform_write — Main streaming pipeline

# COMMAND ----------

from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StringType, TimestampType
from pyspark.sql.functions import col
from src.transformations import transform_events

spark = SparkSession.getActiveSession() or SparkSession.builder.getOrCreate()

INPUT_PATH = "dbfs:/FileStore/streaming_demo/landing"
OUTPUT_PATH = "dbfs:/FileStore/streaming_demo/delta"
CHECKPOINT_PATH = "dbfs:/FileStore/streaming_demo/checkpoints"

# Schema for raw JSON
schema = StructType() \
    .add("user_id", StringType()) \
    .add("event", StringType()) \
    .add("timestamp", StringType())

# Read as a stream
raw_stream = (spark.readStream
    .schema(schema)
    .option("maxFilesPerTrigger", 1)  # small micro-batches for demo
    .json(INPUT_PATH)
)

# Transform
agg_stream = transform_events(raw_stream)

# Write aggregated results to Delta
query = (agg_stream.writeStream
    .format("delta")
    .outputMode("append")
    .option("checkpointLocation", f"{CHECKPOINT_PATH}/events_agg")
    .start(f"{OUTPUT_PATH}/events_agg")
)

print("Streaming started. Stop the cell to terminate.")
query.awaitTermination()
