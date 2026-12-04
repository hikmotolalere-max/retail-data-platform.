# SQL Analysis Interpretations

## 1. Monthly Revenue vs Previous Month

**Purpose:**
To track monthly revenue and compare each month's revenue with the previous month.

**Method:**
The query groups non-cancelled orders by month and uses the SQL `LAG()` window function to retrieve the previous month's revenue. It also calculates the difference between the current and previous month's revenue.

**Findings:**
- February revenue increased compared with January.
- March revenue decreased compared with February.
- April recorded the highest monthly revenue in the period analysed.
- May revenue decreased compared with April.

**Business Insight:**
Monthly revenue changes over time. The business can investigate the factors that contributed to April's increase and May's decline to improve sales planning and decision-making.

## 2. Top 5 Products by Revenue per Category

**Purpose:**
To identify the five products generating the highest revenue in each product category.

**Method:**
The query calculates product revenue by multiplying the quantity sold by the unit price. It then uses the SQL `ROW_NUMBER()` window function to rank products within each category.

**Findings:**
- Electric Shaver generated the highest revenue in Beauty & Personal Care.
- Perfume Spray and Hair Dryer were also among the top-performing products in that category.
- Revenue contribution differs across products.

**Business Insight:**
The business can use these results to identify high-revenue products, improve inventory planning, and make better product promotion decisions.

## 3. Customer Lifetime Value and Segmentation

**Purpose:**
To estimate how much revenue each customer has generated and group customers into Gold, Silver, and Bronze tiers.

**Method:**
The query calculates each customer's total spending and number of orders, excluding cancelled orders. It assigns customer tiers using the following proposed thresholds:

- **Gold:** ₦500,000 and above
- **Silver:** ₦200,000 to ₦499,999
- **Bronze:** Below ₦200,000

**Findings:**
- Some customers generated more than ₦500,000 in revenue.
- The highest customer value in the results was ₦691,425.
- The Gold, Silver, and Bronze categories help distinguish customers by spending level.

**Business Insight:**
Customer segmentation can help the business plan loyalty rewards, targeted promotions, and customer retention activities.

**Limitation:**
The calculation is based on the order records available in the dataset. It represents estimated customer value from the available data and may not reflect each customer's complete lifetime spending.

**Note:**
The spending thresholds are proposed business rules for this analysis, not predefined company standards.

## 4. Payment Success Rate by Payment Method

**Purpose:**
To compare payment success rates across different payment methods.

**Method:**
The query groups payment records by payment method, counts successful payments, and calculates the percentage of successful payments.

**Findings:**
- Pay on Delivery recorded the highest success rate at 79.55%.
- Bank Transfer followed closely at 79.37%.
- Card recorded the lowest success rate at 75.26%.
- The success rates across all five payment methods were relatively close.

**Business Insight:**
The business can monitor payment failures and investigate whether particular payment methods need technical improvements or additional customer support.

## 5. New vs Returning Customers by Month

**Purpose:**
To measure how many customers made their first recorded purchase and how many had purchased before each month.

**Method:**
The query identifies each customer's first non-cancelled order month and compares it with their activity in subsequent months. Cancelled orders are excluded.

**Findings:**
- January and February customer figures should be interpreted using the complete query output.
- March recorded 38 new customers and 11 returning customers.
- April recorded 36 new customers and 40 returning customers.
- May recorded 32 new customers and 49 returning customers.
- Returning customers outnumbered new customers in April and May.

**Business Insight:**
The increase in returning customers from March to May suggests stronger repeat-purchase activity during the period. The business can build on this by improving customer experience and introducing customer retention strategies.

**Limitation:**
The first order month is based on the earliest non-cancelled order available in the dataset. If earlier customer transactions are missing, the query may classify an existing customer as new within the available data period.
