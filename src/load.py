#load 
import os
os.environ["TZ"]="UTC"
from pyspark.sql import SparkSession


spark = (
    SparkSession.builder
    .config("spark.sql.session.timeZone", "UTC")
    .getOrCreate()
)
OUTPUT_PATH="data/github_repo"

def load(df):
        
    spark_df = spark.createDataFrame(df)
    spark_df.write.mode("overwrite").parquet(OUTPUT_PATH)
    spark.read.parquet(OUTPUT_PATH).show()

''' if __name__ == "__main__":
        
        load(transform(extract(df)))



'''