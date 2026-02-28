from app.spark_engine.session import get_spark_session
from app.spark_engine.loader import load_dataset
from app.profiling.profiler import profile_dataset
from app.utils.json_writer import save_profile_to_json

spark = get_spark_session()

df = load_dataset(spark, "data/sample_datasets/orders.csv")

profile = profile_dataset(df)

save_profile_to_json(profile, "data/sample_datasets/orders_profile.json")

print("Profiling complete.")