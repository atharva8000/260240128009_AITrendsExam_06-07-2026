from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TitanicData").getOrCreate()

titanic_df = spark.read.csv('/content/titanic (1).csv', header=True, inferSchema=True)

titanic_df.printSchema()

titanic_df.show(10)

from pyspark.sql.functions import col, when
titanic_df_cleaned = titanic_df.filter(col('age').isNotNull())

titanic_df_with_age_group = titanic_df_cleaned.withColumn(
    'age_group',
    when(col('age') < 18, 'child')
    .when((col('age') >= 18) & (col('age') <= 59), 'Adult')
    .otherwise('senior')
)

titanic_df_with_age_group.printSchema()
titanic_df_with_age_group.show(10)

titanic_df_with_age_group.createOrReplaceTempView("titanic")
print("DataFrame registered as temporary view 'titanic'.")

passenger_count_per_class = spark.sql("SELECT pclass, COUNT(*) as passenger_count FROM titanic GROUP BY pclass ORDER BY pclass")
passenger_count_per_class.show()


average_age_per_class = spark.sql("SELECT pclass, AVG(age) as average_age FROM titanic GROUP BY pclass ORDER BY pclass")
average_age_per_class.show()

top_5_oldest_passengers = spark.sql("SELECT * FROM titanic ORDER BY age DESC LIMIT 5")
top_5_oldest_passengers.show()

output_directory = "/content/transformed_titanic_data"

titanic_df_with_age_group.write.csv(output_directory, header=True, mode='overwrite')

print(f"Transformed DataFrame saved as CSV to: {output_directory}")
