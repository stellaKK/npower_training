# Retail Sales Dashboard (Google BigQuery + Tableau)

A business intelligence project I completed in the **NPower Canada AI & Data Analytics program** (2026).
I took raw retail data, cleaned and organized it with SQL in **Google BigQuery**, and built an interactive **Tableau** dashboard that answers everyday business questions about sales, products, stores, and customers.

**[View the live dashboard on Tableau Public](https://public.tableau.com/app/profile/stella.zhu4472/viz/npower-project-sales-dashboard/SalesOverview)**

---

## The business questions

A retail company with several stores wants to understand:

- How much are we selling, and how much profit are we making?
- How do sales change month to month?
- Which product categories, products, and stores perform best (and worst)?
- Who are our customers (age, gender, city, how long they have been members)?
- Do discounts actually bring in more revenue?

## The data

- **Source:** [Retail Sales Dataset on Kaggle](https://www.kaggle.com/datasets/buharishehu/retail-sales-dataset) (simulated data, public domain)
- **Size:** about 5,000 sales transactions, from August 2023 to September 2025
- **Four tables** that link together:

| Table | What it holds |
|-------|---------------|
| Transactions | Each sale: date, customer, product, store, quantity, discount, payment method |
| Customers | Gender, birth date, city, membership join date |
| Products | Product name, category, subcategory, selling price, cost price |
| Stores | Store name, city, region |

## How I prepared the data (ETL in Google BigQuery)

I loaded the raw dataset into Google BigQuery and cleaned it with SQL.
I organized the work in three layers, known as the **Medallion Architecture**.

| Layer | In plain words | What happens here |
|-------|----------------|-------------------|
| **Bronze** | Raw data | The original files, loaded as-is. Nothing is changed, so I can always go back to the source. |
| **Silver** | Clean data | Errors fixed and formats made consistent, so the data can be trusted. |
| **Gold** | Dashboard-ready data | Tables shaped for reporting, with extra calculated fields the dashboard needs. |

**Cleaning steps (Bronze → Silver):**

- Made all dates use the same format
- Removed rows with missing values or invalid IDs
- Converted prices and quantities into numbers so they can be calculated
- Checked that every sale links to a real customer, product, and store

**New calculated fields (Silver → Gold):**

| Field | Meaning | Formula (BigQuery SQL) |
|-------|---------|------------------------|
| Age | Customer's age today | `DATE_DIFF(CURRENT_DATE(), BirthDate, YEAR)` |
| Tenure | Years since the customer joined | `DATE_DIFF(CURRENT_DATE(), JoinDate, YEAR)` |
| Profit | Money earned after product cost | `(UnitPrice - CostPrice) * Quantity` |


## The dashboard (Tableau)

The dashboard has 4 pages:

1. **Sales Overview** - Total revenue, total profit, and average order value, plus the monthly revenue trend and revenue by category, store, and discount level
2. **Sales Details** - Revenue by store and by product, with a searchable list of individual transactions
3. **Customer Insights** - Customers by age group and gender, top 15 cities by revenue, and how long customers have been members, with filters for store and category
4. **Product & Store Performance** - Top 10 and bottom 10 products, profit by category, and a side-by-side store comparison

## Key findings

- **About $14.3M in revenue and $5.0M in profit** over the period, with an average order value of about $2,860
- **Electronics and Fashion bring in most of the revenue**; Groceries is much smaller
- **The five stores perform at a similar level**, so no single store is carrying the business
- **Bigger discounts did not bring in more revenue**: sales stayed at a similar level at 0%, 5%, 10%, and 15% discount, which suggests the business may be giving away margin without gaining sales
- **Monthly revenue is fairly steady**; the drop in the last month is because September 2025 is only partly covered by the data


## Tools and skills

- **Google BigQuery / SQL** - loading, cleaning, joining, and checking data
- **Medallion Architecture** - organizing data in Bronze, Silver, and Gold layers
- **Data modelling** - linking a sales table to customer, product, and store tables (star schema)
- **Tableau** - interactive dashboards, KPIs, filters, and charts
- **Business communication** - requirements, strategy, and executive summary documents


