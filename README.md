# Supermarket Sales Dashboard

An interactive business intelligence dashboard built with Streamlit and Plotly.

**Live app:** https://bidm-bi-app-supermarket-dashboard.streamlit.app

## Dataset

Supermarket Sales (Kaggle, by Aung Pyae)
https://www.kaggle.com/datasets/aungpyaeap/supermarket-sales

1,000 invoices from three supermarket branches in Myanmar (January to March 2019).

## Features

- Three sidebar filters: Branch, Product line, Customer type
- KPI cards: Total Revenue, Average Invoice, Items Sold, Average Rating
- Three interactive Plotly charts: revenue trend, revenue by product line and branch, price vs rating
- Automatic insight that updates with the filters
- Download button for the filtered data as CSV

## Run locally

```
pip install -r requirements.txt
python -m streamlit run app.py
```

## Screenshots

![Dashboard overview](screenshots/dashboard.png)
![Dashboard 2](screenshots/dashboard2.png)
![Dashboard 3](screenshots/dashboard3.png)
![Dashboard 4](screenshots/dashboard4.png)
![Dashboard 5](screenshots/dashboard5.png)

## Business recommendations

## Business recommendations

1. **Learn from Branch B in Health and beauty.** This is the weakest product line overall (49,193.74), and Branch A earns only 12,597.75 from it versus 19,980.66 at Branch B. Compare shelf placement, promotions, and stock between the two branches and copy what works at B.
2. **Match stock and promotions to each branch's strengths.** Branch C leads in Food and beverages (23,766.86) and Fashion accessories (21,560.07) but is weakest in Home and lifestyle (13,895.55), where Branch A leads with 22,417.20. Branches can share practices, and each should stock more of what already sells there.
3. **Plan around revenue swings instead of discounting for ratings.** Daily revenue ranges from 934.24 (2019-02-13) to 7,474.05 (2019-03-09) with no steady trend, so staffing and stock should be planned around peak days. Price has almost no relationship with rating (correlation -0.009), so lowering prices will not raise satisfaction.