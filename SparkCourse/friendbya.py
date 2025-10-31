from pyspark.sql import SparkSession
from pyspark.sql import functions as func

spark = SparkSession.builder.appName("SparkSQL").getOrCreate()

people = spark.read.option("header", "true").option("inferSchema", "true")\
    .csv("/Users/hszczepanowska/Documents/SparkCourse/fakefriends-header.csv")

people.groupBy("age").avg("friends").sort("age").show()

people.groupBy("age").agg(func.round(func.avg("friends"), 2).alias("avg_friends")).sort("age").show()

spark.stop()