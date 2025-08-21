
# Databricks notebook source
# MAGIC %md
# MAGIC # 20_query_results — Inspect Delta outputs

# COMMAND ----------

from pyspark.sql import SparkSession
spark = SparkSession.getActiveSession() or SparkSession.builder.getOrCreate()

OUTPUT_PATH = "dbfs:/FileStore/streaming_demo/delta"

print("Aggregated results (top 20):")
df = spark.read.format("delta").load(f"{OUTPUT_PATH}/events_agg")
display(df.orderBy(df["window"].start.desc()).limit(20))

print("Row count:", df.count())
