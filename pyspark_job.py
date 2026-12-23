"""Databricks version: Delta Lake Medallion with Unity Catalog + Auto Loader."""
from pyspark.sql import functions as F, Window
bronze=(spark.readStream.format("cloudFiles").option("cloudFiles.format","csv")
        .load("/Volumes/healthcare/bronze/claims"))
w=Window.partitionBy("claim_id").orderBy(F.col("service_date").desc())
silver=(bronze.withColumn("rn",F.row_number().over(w)).filter("rn=1 AND billed>0 AND paid<=billed")
        .withColumn("member_key",F.sha2("member_id",256)).drop("member_id","rn"))
silver.write.format("delta").mode("overwrite").saveAsTable("healthcare.silver.claims")
