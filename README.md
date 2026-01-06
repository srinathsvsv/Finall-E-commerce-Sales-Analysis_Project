# Week 4 – Final Project
## E-Commerce Sales Analysis & Visualization

---

## 📌 Project Overview
This project is part of **Week-4 of The Developers Arena Internship Program**.  
The goal of the project is to perform a **complete data analysis workflow** on an e-commerce sales dataset and generate meaningful **business insights through visualizations**.

The project demonstrates:
- Data loading and cleaning
- Calculating sales and profit metrics
- Creating multiple charts using Matplotlib
- Explaining insights based on visual patterns
- Preparing a structured analysis report

Dataset used: `sales_dataset.xlsx`

---

## 🎯 Project Objectives
- Build an end-to-end Python data analysis pipeline  
- Use **pandas** for data processing and grouping  
- Create **2 or more data visualizations** (extended to 7 charts)  
- Interpret results instead of only displaying numbers  
- Prepare professional-quality documentation and report  

---

## 🛠️ Technologies & Libraries Used
- Python 3.x  
- Pandas  
- NumPy  
- Matplotlib  
- OpenPyXL (for reading Excel files)

---

## ⚙️ Setup & Execution Instructions

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Project Folder Structure
```
README.md
main.py
requirements.txt

data/
 └── sales_dataset.xlsx

visualizations/
 ├── profit_by_itemtype_bar.png
 ├── revenue_by_region_pie.png
 ├── sales_trend_line.png
 ├── revenue_vs_profit_itemtype.png
 ├── revenue_by_channel_pie.png
 ├── units_sold_itemtype_bar.png
 └── profit_trend_line.png

report/
 └── project_report.md
```
 
### 3️⃣ Run the Project
```bash
python main.py
```
All generated charts will be saved automatically inside the visualizations/ folder.

## 📊 Key Metrics Calculated
- Total Revenue
- Total Profit
- Average Profit per Order
- Revenue & Profit by Item Type
- Revenue by Region and Channel
- Monthly Sales & Profit Trends

## 📈 Visualizations Created

The project includes the following charts:
1. Profit by Item Type (Bar Chart)
2. Revenue Share by Region (Pie Chart)
3. Monthly Sales Trend (Line Chart)
4. Revenue vs Profit by Item Type (Bar Chart)
5. Revenue Share by Sales Channel (Pie Chart)
6. Units Sold by Item Type (Bar Chart)
7. Monthly Profit Trend (Line Chart)

## 🧠 Insights Summary
- Some product categories generate high revenue but lower profit, revealing margin differences
- Certain regions contribute a larger share of total revenue
- Online vs Offline sales comparison highlights dominant channel performance
- Unit volume does not always correlate with profitability
- Monthly sales and profit trends help identify performance fluctuations over time

## 🧾 Documentation
A detailed analysis and interpretation of results is included in:
```bash
report/project_report.md
```

## ✅ Conclusion
This project demonstrates a complete beginner-friendly data analysis workflow and shows how raw business data can be transformed into useful insights using Python and visualization techniques.

## 👤 Author
Prepared as part of The Developers Arena Internship – Week 4 Final Project.
