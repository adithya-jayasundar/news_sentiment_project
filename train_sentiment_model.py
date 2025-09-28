from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from pyspark.ml.feature import Tokenizer, HashingTF, IDF, StringIndexer
from pyspark.ml.classification import LogisticRegression
from pyspark.ml import Pipeline

# Initialize Spark session
spark = SparkSession.builder.appName("SentimentModelTraining").getOrCreate()

# Load training data (replace with your dataset path)
data = spark.createDataFrame([
    ("I love this product", "positive"),
    ("This is the worst thing ever", "negative"),
    ("Absolutely fantastic!", "positive"),
    ("I hate it", "negative"),
    ("Not bad, could be better", "negative"),
    ("Best purchase I've made", "positive")
], ["text", "label"])

# Preprocessing steps
tokenizer = Tokenizer(inputCol="text", outputCol="words")
hashingTF = HashingTF(inputCol="words", outputCol="rawFeatures")
idf = IDF(inputCol="rawFeatures", outputCol="features")
labelIndexer = StringIndexer(inputCol="label", outputCol="labelIndex")

# Model training
lr = LogisticRegression(featuresCol="features", labelCol="labelIndex")

# Create pipeline
pipeline = Pipeline(stages=[tokenizer, hashingTF, idf, labelIndexer, lr])

# Train model
model = pipeline.fit(data)

# Save the model
model.save("sentiment_model")

print("Model training complete. Sentiment model saved as 'sentiment_model'.")

# Stop Spark session
spark.stop()
