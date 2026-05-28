# Advanced Web Scraping and Analytics Dashboard

## 📌 Project Overview

This project is an advanced web scraping and data analytics system developed using Python. The project automates multi-page data extraction from websites, transforms raw data into structured datasets, generates insightful visualizations, and provides an interactive analytics dashboard.

The project was developed as part of a Data Analytics Internship Task at CodeAlpha.

---

# 🚀 Features

* Multi-page web scraping using Scrapy
* Data extraction from public web pages
* JSON dataset generation
* Excel dataset conversion
* Data visualization using Matplotlib
* Interactive analytics dashboard using Streamlit
* Author frequency analysis
* Tags distribution analysis
* Error handling implementation

---

# 🛠️ Technologies Used

* Python
* Scrapy
* Pandas
* Matplotlib
* Streamlit
* OpenPyXL

---

# 📂 Project Structure

```bash
CodeAlpha/
│
├── quotes.json
├── quotes_data.xlsx
├── convert_to_excel.py
├── charts.py
├── dashboard.py
├── authors_bar_chart.png
├── tags_pie_chart.png
│
└── quotes_scraper/
```

---

# 📊 Dashboard Features

* Dataset Preview
* Top Authors Analysis
* Tags Distribution Analysis
* Interactive Filters
* Data Visualization Charts
* Real-Time Analytics Interface

---

# ▶️ How to Run the Project

## Step 1: Install Required Libraries

```bash
pip install scrapy pandas matplotlib streamlit openpyxl
```

---

## Step 2: Run Scrapy Spider

```bash
scrapy crawl quotes -o quotes.json
```

---

## Step 3: Convert JSON to Excel

```bash
python convert_to_excel.py
```

---

## Step 4: Generate Charts

```bash
python charts.py
```

---

## Step 5: Run Dashboard

```bash
python -m streamlit run dashboard.py
```

---

# 📈 Output

The project generates:

* Structured JSON dataset
* Excel dataset
* Author analysis charts
* Tags distribution charts
* Interactive Streamlit dashboard

---

# 🎯 Learning Outcomes

Through this project, the following skills were developed:

* Web Scraping
* Data Cleaning
* Data Transformation
* Data Visualization
* Dashboard Development
* Python Automation
* Analytics Workflow Design

---

# 📷 Screenshots

Add dashboard screenshots here after running the project.

---

# 📌 Future Improvements

* Add dark mode dashboard
* Deploy dashboard online
* Add real-time scraping
* Add database integration
* Create advanced analytics reports

---

# 👨‍💻 Author

Bharatsinh Rathod

Data Analytics Intern at CodeAlpha
