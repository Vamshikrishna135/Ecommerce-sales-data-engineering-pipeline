from pyspark.sql import functions as F

# Read Silver Layer
silver_df = spark.table("workspace.default.silver_orders")

# 1. Delivered Orders
gold_delivered_orders = (
    silver_df
    .filter(F.col("order_status") == "Delivered")
)

gold_delivered_orders.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.default.gold_delivered_orders")


# 2. City-wise Sales Analysis
gold_city_sales = (
    gold_delivered_orders
    .groupBy("city")
    .agg(
        F.countDistinct("order_id").alias("total_orders"),
        F.sum("order_amount").alias("total_revenue"),
        F.avg("order_amount").alias("average_order_value")
    )
)

gold_city_sales.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.default.gold_city_sales")


# 3. Category-wise Sales Analysis
gold_category_sales = (
    gold_delivered_orders
    .groupBy("category")
    .agg(
        F.countDistinct("order_id").alias("total_orders"),
        F.sum("order_amount").alias("total_revenue"),
        F.avg("order_amount").alias("average_order_value")
    )
)

gold_category_sales.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.default.gold_category_sales")


# 4. Product-wise Sales Analysis
gold_product_sales = (
    gold_delivered_orders
    .groupBy("product_name")
    .agg(
        F.sum("quantity").alias("total_quantity_sold"),
        F.sum("order_amount").alias("total_revenue")
    )
)

gold_product_sales.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.default.gold_product_sales")


# 5. Payment Method Analysis
gold_payment_analysis = (
    gold_delivered_orders
    .groupBy("payment_mode")
    .agg(
        F.countDistinct("order_id").alias("total_orders"),
        F.sum("order_amount").alias("total_revenue")
    )
)

gold_payment_analysis.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.default.gold_payment_analysis")


# 6. Order Summary
gold_order_summary = (
    silver_df
    .groupBy("order_status")
    .agg(
        F.countDistinct("order_id").alias("total_orders"),
        F.sum("order_amount").alias("total_order_amount")
    )
)

gold_order_summary.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.default.gold_order_summary")


# 7. Overall Sales Summary
gold_sales_summary = (
    gold_delivered_orders
    .agg(
        F.countDistinct("order_id").alias("total_orders"),
        F.sum("order_amount").alias("total_revenue"),
        F.sum("quantity").alias("total_quantity_sold"),
        F.avg("order_amount").alias("average_order_value")
    )
)

gold_sales_summary.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.default.gold_sales_summary")


print("Gold Layer tables created successfully!")
