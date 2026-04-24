from pdb import pm

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df=pd.read_csv("C:\\Users\\harma\\Downloads\\Nike_Sales_Uncleaned.csv")
print(df.info())
print(df.isnull().sum())

df["Order_Date"]=df["Order_Date"].astype("datetime64[ns]")

#print(df["Size"].head(10))
def size(x):
    if x in ["S","M","L","XL"]:
        return x
    if x in ["1,2,3,4,5"]:
        return "S"
    elif x in ["6,7,8,9"]:
        return "M"
    elif x in ["10,11,12,13"]:
        return "L"
    elif x in ["14,15,16,17"]:
        return "XL"
def unit(x):
    if x <0:
        return -x
    else:
        return x
    
def city(x):
    if x in ["bangalore","banglore","bengaluru"]:
        return "Bangalore"  
    elif x in ["chennai","chenai"]:
        return "Chennai"
    elif x in ["delhi","delhii"]:
        return "Delhi"
    elif x in ["hyderabad","hyderbad","hyd"]:
        return "Hyderabad"
    else:        return x
df["Size"]=df["Size"].apply(size)
df["Size"]=df["Size"].fillna((df["Size"].mode()[0]))


#print(df["Units_Sold"].head(10))
df["Units_Sold"]=df["Units_Sold"].apply(unit)

df["Units_Sold"]=df["Units_Sold"].fillna((df["Units_Sold"].mean().round(0)))
#print(df["MRP"].head(10))
df["MRP"]=df["MRP"].fillna((df["MRP"].mean().round(2)))
df["MRP"]=df["MRP"].apply(unit)

df["Discount_Applied"]=df["Discount_Applied"].fillna(0)

df["Revenue"]=(df["Units_Sold"]*df["MRP"]*(1-df["Discount_Applied"])).round(2)
df.drop(df[df["Revenue"] == 0].index, inplace=True)#print(df["Order_Date"].head(10))
df["Order_Date"]=df["Order_Date"].fillna(method="ffill")

df['Region'] = df['Region'].str.strip().str.lower()

df['Region']=df['Region'].fillna(df['Region'].mode()[0])
df['Region'] = df['Region'].apply(city)


df["Profit"]=df["Profit"].apply(unit)
df["Profit"]=df["Profit"].fillna((df["Profit"].mean().round(2)))
print(df.isnull().sum())

#print(df["Order_ID"].duplicated().sum()) 
df.drop_duplicates(subset=["Order_ID"], inplace=True)


print("_"*80)
print("total revenue",df["Revenue"].sum().round(2))
print("total profit",df["Profit"].sum().round(2))

print("_"*80)

print(df.groupby("Product_Line")["Revenue"].sum().sort_values(ascending=False))

print("_"*80)
print(df.groupby("Region")["Revenue"].sum())

print("_"*80)
print(df.groupby("Sales_Channel")["Revenue"].sum())

print("_"*80)

print(df.groupby("Product_Line")["Profit"].sum())
#print((df["Profit"] / df["Revenue"]).mean())

print("_"*80)

print(df["Discount_Applied"].corr(df["Units_Sold"]))

print("_"*80)
print(df["Discount_Applied"].corr(df["Profit"]))

print("_"*80)

print("Top 5 Products by Units Sold:")
print(df.groupby("Product_Name")["Units_Sold"].sum().nlargest(5))

print("_"*80)
print("Top 5 Products by Profit:")
print(df.groupby("Product_Name")["Profit"].sum().nlargest(5))

print("_"*80)

print("Top 5 Sizes by Units Sold:")
print(df.groupby("Size")["Units_Sold"].sum().nlargest(5))

print("_"*80)

print("month-wise revenue:")
print(df.groupby(df["Order_Date"].dt.month)["Revenue"].sum())

print("_"*80)

print(df.groupby(["Region","Sales_Channel"])["Revenue"].sum())

print("_"*80)

print((df["Revenue"] / df["Units_Sold"]).mean().round(2))

print("-"*80)

print("Key Performance Metrics\nTotal Revenue: ₹21,665,760.53\nTotal Profit: ₹3,598,261.43\nProfit Margin: 16.34% (healthy profitability)\nAverage Revenue per Unit: ₹4,804.72")
print("Profit Margin: 16.34% (healthy profitability)")
print("Average Revenue per Unit: ₹4,804.72")

print("_"*80)
print("By Revenue Generation:\n Training products lead with ₹4.75M revenue\n Lifestyle products follow closely with ₹4.53M\nBasketball products generate ₹4.37M")

print("_"*80)
print("By Profit Contribution:\nTraining products most profitable at ₹765,671\nLifestyle products second at ₹725,636\nProfit distribution relatively balanced across categories")

print("_"*80)
print("Top Performing Products:\nUnits Sold Leaders: SuperRep Go (293 units), Flex Trainer (255), LeBron 20 (252)\nProfit Leaders: SuperRep Go (₹221,408), LeBron 20 (₹216,304), Flex Trainer (₹204,883)")

print("_"*80)
print("Regional Performance:\nMumbai leads revenue generation with ₹4.00M\nBangalore follows with ₹3.65M\nRegional distribution relatively balanced across major cities")

print("_"*80)
print("Sales Channel Analysis\nOnline vs Retail: Nearly equal revenue split (₹10.89M Online vs ₹10.77M Retail)\nOnline sales slightly outperform retail by approximately ₹173,320")

print("_"*80)
print("Seasonal Trends\nPeak Month: October with ₹2.17M revenue\nLowest Month: February with ₹1.45M revenue\nClear seasonal pattern with Q4 (Oct-Dec) showing strongest performance")

print("_"*80)
print("Size Performance \nSize L dominates sales with 2,737 units\nXL follows with 898 units\nClear preference for larger sizes in the market")

print("_"*80)
print("Pricing & Discount Strategy\nDiscounts show weak correlation with Units Sold (0.008) and Profit (0.019)\nSuggests discounts may not be driving significant volume or profitability improvements\nConsider reviewing discount strategy effectiveness")

print("_"*80)
print("Recommendations\nFocus on Training & Lifestyle categories for maximum revenue impact\nLeverage Mumbai market success as benchmark for other regions\nMaintain balanced online/retail presence given near-equal performance\nOptimize inventory for Size L as primary demand driver\nReview discount strategy given weak correlation with key metrics")
print("_"*40,"xxxxxx","_"*40)

# Visualization: generate charts with matplotlib 
if 'Product_Line' in df.columns and 'Revenue' in df.columns:
    rev_by_cat = df.groupby('Product_Line')['Revenue'].sum().sort_values(ascending=True)
    plt.figure(figsize=(8,5))
    plt.barh(rev_by_cat.index, rev_by_cat.values, color='tab:blue')
    plt.title('Revenue by Product Line')
    plt.xlabel('Revenue')
    plt.tight_layout()
    plt.show()

if 'Region' in df.columns and 'Revenue' in df.columns:
    rev_by_region = df.groupby('Region')['Revenue'].sum().sort_values(ascending=True)
    plt.figure(figsize=(8,5))
    plt.barh(rev_by_region.index, rev_by_region.values, color='tab:green')
    plt.title('Revenue by Region')
    plt.xlabel('Revenue')
    plt.tight_layout()
    plt.show()


if 'Order_Date' in df.columns and 'Revenue' in df.columns:
    monthly = df.groupby(df['Order_Date'].dt.month)['Revenue'].sum()
    plt.figure(figsize=(8,4))
    plt.plot(monthly.index, monthly.values, marker='o', color='tab:purple')
    plt.title('Monthly Revenue')
    plt.xlabel('Month')
    plt.ylabel('Revenue')
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()


if 'Size' in df.columns and 'Units_Sold' in df.columns:
    size_units = df.groupby('Size')['Units_Sold'].sum().sort_values(ascending=False)
    plt.figure(figsize=(6,4))
    plt.bar(size_units.index, size_units.values, color='tab:orange')
    plt.title('Units Sold by Size')
    plt.xlabel('Size')
    plt.ylabel('Units Sold')
    plt.tight_layout()
    plt.show()


if 'Discount_Applied' in df.columns and 'Units_Sold' in df.columns:
    x = df['Discount_Applied'].astype(float).values
    y = df['Units_Sold'].astype(float).values
  
    mask = ~np.isnan(x) & ~np.isnan(y)
    if mask.sum() > 0:
        xm = x[mask]; ym = y[mask]
        plt.figure(figsize=(6,4))
        plt.scatter(xm, ym, s=10, color='tab:cyan', alpha=0.6)
     
        plt.title('Discount vs Units Sold')
        plt.xlabel('Discount Applied')
        plt.ylabel('Units Sold')
        plt.tight_layout()
        plt.show()


if 'Discount_Applied' in df.columns and 'Profit' in df.columns:
    x = df['Discount_Applied'].astype(float).values
    y = df['Profit'].astype(float).values
    mask = ~np.isnan(x) & ~np.isnan(y)
    if mask.sum() > 0:
        xm = x[mask]; ym = y[mask]
        plt.figure(figsize=(6,4))
        plt.scatter(xm, ym, s=10, color='tab:gray', alpha=0.6)
  
        plt.title('Discount vs Profit')
        plt.xlabel('Discount Applied')
        plt.ylabel('Profit')
        plt.tight_layout()
        plt.show()

