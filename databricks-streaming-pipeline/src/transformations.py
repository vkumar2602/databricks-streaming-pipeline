
# Databricks Streaming Pipeline - Transformations
from pyspark.sql import DataFrame
from pyspark.sql.functions import col, window, count, to_timestamp, coalesce, current_timestamp
from pyspark.sql.types import TimestampType

def clean_events(df: DataFrame) -> DataFrame:
    """Normalize and minimally validate raw events.
    Expected columns: user_id (string), event (string), timestamp (timestamp or string).
    If `timestamp` missing or null, fills with current timestamp.
    """
    ts = to_timestamp(col("timestamp")).cast(TimestampType())
    df2 = df.withColumn("timestamp", coalesce(ts, current_timestamp()))
    return df2.select("user_id", "event", "timestamp")

def transform_events(df: DataFrame, watermark: str = "2 minutes") -> DataFrame:
    """Apply watermarking and aggregate counts per user per 1-minute window."""
    cleaned = clean_events(df)
    agg = (cleaned
        .withWatermark("timestamp", watermark)
        .groupBy(
            col("user_id"),
            window(col("timestamp"), "1 minute")
        )
        .agg(count("*").alias("event_count"))
    )
    return agg
