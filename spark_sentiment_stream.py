from pyspark.sql import SparkSession
from pyspark.sql.functions import udf
from pyspark.sql.types import StringType
from pyspark.ml import PipelineModel
import re
import pandas as pd
import os

def clean_text(text):
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text.lower()

def write_to_csv(batch_df, batch_id):
    pdf = batch_df.toPandas()
    if not pdf.empty:
        if not os.path.exists('predictions.csv'):
            pdf.to_csv('predictions.csv', index=False)
        else:
            pdf.to_csv('predictions.csv', mode='a', header=False, index=False)

if __name__ == "__main__":
    spark = SparkSession.builder.appName("NewsSentimentStreaming").getOrCreate()
    spark.sparkContext.setLogLevel("WARN")

    # Load pre-trained sentiment model (train separately and save as 'sentiment_model')
    model = PipelineModel.load("sentiment_model")

    # UDF for cleaning text
    clean_udf = udf(clean_text, StringType())

    # Read from socket
    lines = spark.readStream.format("socket").option("host", "localhost").option("port", 9999).load()
    news_df = lines.withColumnRenamed("value", "raw_text")
    news_df = news_df.withColumn("cleaned", clean_udf(news_df.raw_text))

    # Predict sentiment
    predictions = model.transform(news_df.withColumnRenamed("cleaned", "text"))
    result = predictions.select("raw_text", "prediction")

    # Write to CSV for dashboard
    query = result.writeStream.outputMode("append").foreachBatch(write_to_csv).start()
    query.awaitTermination()
