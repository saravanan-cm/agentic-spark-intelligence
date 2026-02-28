from pyspark.sql.functions import col, count, when
from pyspark.sql.types import NumericType


def profile_dataset(df):
    profile = {}

    # Basic stats
    profile["row_count"] = df.count()
    profile["column_count"] = len(df.columns)

    columns_info = []

    for field in df.schema.fields:
        column_name = field.name
        data_type = str(field.dataType)

        col_profile = {
            "column_name": column_name,
            "data_type": data_type,
        }

        # Null count
        null_count = df.filter(col(column_name).isNull()).count()
        col_profile["null_count"] = null_count

        # Distinct count
        distinct_count = df.select(column_name).distinct().count()
        col_profile["distinct_count"] = distinct_count

        # Numeric stats
        if isinstance(field.dataType, NumericType):
            stats = df.select(column_name).describe().collect()
            col_profile["stats"] = {row["summary"]: row[column_name] for row in stats}

        columns_info.append(col_profile)

    profile["columns"] = columns_info

    return profile