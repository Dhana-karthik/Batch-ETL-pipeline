import os 
os.environ["TZ"] = "UTC"
import logging 
from databricks.connect import DatabricksSession

logger = logging.getLogger(__name__)
TABLE_NAME = "workspace.default.git_repo_datasets"

def load(df):
    spark = DatabricksSession.builder.profile("DEFAULT").serverless().getOrCreate()
    spark.conf.set("spark.sql.session.timeZone", "UTC")

    spark_df = spark.createDataFrame(df)
    logging.info("storing the dataset as spark dataframe ")
    spark_df.write.mode("overwrite").saveAsTable(TABLE_NAME)
    spark.table(TABLE_NAME).show()

    return TABLE_NAME