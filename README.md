#  Nike Sales Data Analysis (Uncleaned Dataset)

##  Overview

This project focuses on **end-to-end Exploratory Data Analysis (EDA)** on an uncleaned Nike sales dataset.
The goal was to simulate a **real-world data analyst workflow**: handling messy data, cleaning it, and extracting meaningful business insights.

---

##  Dataset

* Dataset: *Nike_Sales_Uncleaned.csv*
* Records: 2500 rows
* Features:

  * Order_ID, Product_Line, Product_Name
  * Units_Sold, MRP, Discount_Applied
  * Revenue, Profit
  * Region, Sales_Channel, Order_Date
  * Size, Gender_Category

---

##  Data Cleaning Steps

The dataset contained significant issues:

* Missing values (Size, Units_Sold, MRP, Discount, Date)
* Inconsistent categorical values (Region, Size)
* Negative values in Units_Sold, Profit, MRP
* Zero revenue rows affecting calculations

### Cleaning performed:

* Converted `Order_Date` to datetime
* Standardized `Region` names (Bangalore, Delhi, etc.)
* Normalized `Size` categories (S, M, L, XL)
* Handled missing values:

  * Numerical → mean imputation
  * Categorical → mode imputation
* Converted negative values to absolute
* Recomputed `Revenue` using:

  ```
  Revenue = Units_Sold × MRP × (1 - Discount)
  ```
* Removed rows with `Revenue = 0`
* Removed duplicate `Order_ID`

---

##  Key Metrics

* **Total Revenue:** ₹21,665,760.53
* **Total Profit:** ₹3,598,261.43
* **Profit Margin:** 16.34%
* **Average Revenue per Unit:** ₹4,804.72

---

##  Key Insights

###  Product Performance

* Training category generates the highest revenue (~₹4.75M) and profit (~₹765K)
* Lifestyle and Basketball categories also contribute significantly
* Indicates strong demand and profitability in training-related products

---

###  Regional Performance

* Mumbai leads revenue (~₹4.0M), outperforming lowest regions by ~15–17%
* Suggests region-specific demand differences
* Opportunity to scale high-performing markets

---

###  Sales Channel Analysis

* Online: ₹10.89M
* Retail: ₹10.77M
* Nearly equal split → strong omnichannel strategy
* No dependency on a single sales channel

---

###  Top Products

* **Best by Sales & Profit:** SuperRep Go
* Other strong performers: LeBron 20, Flex Trainer
* These products are key revenue drivers

---

###  Size Demand

* Size L dominates sales (2737 units)
* Significant demand skew toward larger sizes
* Important for inventory planning

---

###  Seasonal Trends

* Peak: October (~₹2.17M revenue)
* Lowest: June (~₹1.33M)
* Strong Q4 performance → likely seasonal demand

---

###  Discount Strategy

* Correlation with Units Sold: **0.008**
* Correlation with Profit: **0.019**

- Discounts have **negligible impact** on both sales and profit

---

##  Business Recommendations

* Focus on **Training & Lifestyle categories** for revenue growth
* Increase investment in **Mumbai and other top-performing regions**
* Maintain strong **online + retail balance**
* Optimize inventory for **Size L demand**
* Re-evaluate **discount strategy** (low effectiveness)

---

##  Tech Stack

* Python
* Pandas
* NumPy

---

## What This Project Demonstrates

* Real-world data cleaning skills
* Handling messy datasets
* Feature engineering
* Business-oriented analysis
* Insight generation with actionable recommendations

---



---

## ⭐ If you found this useful

Give it a star and connect with me!
