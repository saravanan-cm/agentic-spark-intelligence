from pyspark.sql import SparkSession


def load_dataset(spark: SparkSession, file_path: str):
    if file_path.endswith(".csv"):
        df = spark.read.option("header", True).csv(file_path, inferSchema=True)
    elif file_path.endswith(".json"):
        df = spark.read.json(file_path)
    elif file_path.endswith(".parquet"):
        df = spark.read.parquet(file_path)
    else:
        raise ValueError("Unsupported file format")

    return df