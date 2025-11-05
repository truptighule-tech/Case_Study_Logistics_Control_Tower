# Minimal Spark Structured Streaming starter that reads CSVs (fallback) and writes states to parquet.
# This is a local-friendly skeleton. For Kafka, uncomment the Kafka read section.
from pyspark.sql import SparkSession
from pyspark.sql.functions import last, to_timestamp
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, TimestampType

spark = SparkSession.builder.appName("LCTSparkLocal").getOrCreate()

# Read static shipments master
shipments = spark.read.option("header", True).csv("data_outputs/shipments.csv", inferSchema=True)

# Read GPS as a streaming source via fileStream (for testing, we use file streams)
schema = StructType([
    StructField("shipment_id", StringType(), True),
    StructField("timestamp", StringType(), True),
    StructField("latitude", DoubleType(), True),
    StructField("longitude", DoubleType(), True),
    StructField("speed_kmph", DoubleType(), True),
])

# For production use: read from Kafka
# gps_df = spark.readStream.format("kafka").option("kafka.bootstrap.servers","localhost:9092")    #   .option("subscribe","gps").load().selectExpr("CAST(value AS STRING) as json_str") ... parse json ...

gps_stream = spark.readStream.schema(schema).option("maxFilesPerTrigger", 1).csv("data_outputs/gps_events.csv")

gps_stream_ts = gps_stream.withColumn("timestamp", to_timestamp("timestamp"))

enriched = gps_stream_ts.join(shipments, on="shipment_id", how="left")

state = enriched.groupBy("shipment_id").agg(
    last("timestamp").alias("last_event_time"),
    last("latitude").alias("last_lat"),
    last("longitude").alias("last_lon"),
    last("speed_kmph").alias("current_speed_kmph"),
)

query = state.writeStream.format("parquet").outputMode("complete")        .option("path", "warehouse/shipments_state")        .option("checkpointLocation", "warehouse/checkpoints/shipments_state")        .start()

query.awaitTermination()
