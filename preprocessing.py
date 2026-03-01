# preprocessing.py
import pandas as pd

def preprocess_data(spark_df):
    # Convert Spark DataFrame to Pandas
    df = spark_df.toPandas()
    print("🔄 Converting Spark DataFrame to Pandas DataFrame...")

    # Basic cleaning
    df = df.dropna()
    df = df[df['temperature'] > 0]
    df['humidity'] = df['humidity'].astype(float)

    print("✅ Preprocessing Completed")
    return df
