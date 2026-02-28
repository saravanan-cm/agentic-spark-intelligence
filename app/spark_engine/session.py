from pyspark.sql import SparkSession


def get_spark_session(app_name: str = "DataSageAI"):
    spark = (
        SparkSession.builder
        .appName(app_name)
        .master("local[*]")
        .config("spark.sql.shuffle.partitions", "8")
        .getOrCreate()
    )
    return spark