
from datetime import datetime
from pyspark.sql import Row
from src.transformations import transform_events, clean_events

def test_clean_events_casts_timestamp(spark):
    data = [Row(user_id="u1", event="click", timestamp="2025-08-21 12:00:00")]
    df = spark.createDataFrame(data)
    out = clean_events(df)
    assert "timestamp" in out.columns
    assert str(out.schema["timestamp"].dataType) == "TimestampType"

def test_transform_events_aggregates(spark):
    data = [
        Row(user_id="u1", event="click", timestamp="2025-08-21 12:00:00"),
        Row(user_id="u1", event="view",  timestamp="2025-08-21 12:00:30"),
        Row(user_id="u2", event="view",  timestamp="2025-08-21 12:01:05"),
    ]
    df = spark.createDataFrame(data)
    out = transform_events(df, watermark="0 minutes")
    rows = out.collect()
    # At least two groups (u1 window 12:00, u2 window 12:01)
    assert len(rows) >= 2
    # Check expected columns
    cols = set(out.columns)
    assert {"user_id", "window", "event_count"}.issubset(cols)
