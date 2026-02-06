# 🛒 Shopping Behaviour Analytics Dashboard

An interactive Streamlit web application for analyzing customer shopping behaviour patterns.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://salesdashboards.streamlit.app/)

## 📊 Overview

This dashboard provides comprehensive analytics for customer shopping behaviour using the Consumer Behavior and Shopping Habits Dataset. It enables data-driven decision-making for retail strategy and customer engagement.

## ✨ Features

### 1. Interactive Dashboard
- **KPI Metrics**: Total revenue, average order value, unique customers, average rating
- **Demographic Analysis**: Purchase distribution by gender and age group
- **Advanced Filters**: Category, gender, age range, payment method, season

### 2. Data Visualization
- **Bar Charts**: Revenue by category, category distribution
- **Line Charts**: Age-based trends, purchase frequency analysis
- **Scatter Plots**: Age vs purchase amount with customizable dimensions
- **Pie Charts**: Gender distribution, payment method popularity

### 3. Layout Components
- **Sidebar**: Filters and navigation
- **Columns**: Comparative visualizations
- **Containers**: Organized content sections
- **Expanders**: Additional metrics and analysis
- **Tabs**: Multiple analysis views

## 🚀 Live Demo

**[View Live App](https://salesdashboards.streamlit.app/)**

## 📁 Project Structure

```
SalesDashboard/
├── lab2.py                        # Main Streamlit application
├── shopping_behavior_updated.csv  # Dataset
├── requirements.txt               # Python dependencies
└── README.md                      # Project documentation
```

## 🛠️ Installation

1. Clone the repository:
```bash
git clone https://github.com/krypton-arch/SalesDashboard.git
cd SalesDashboard
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the app:
```bash
streamlit run lab2.py
```

## 📦 Dependencies

- streamlit
- pandas
- plotly

## 📊 Dataset

The application uses the [Consumer Behavior and Shopping Habits Dataset](https://www.kaggle.com/datasets/grandmaster07/shopping-behaviour-dataset) from Kaggle.

### Dataset Features:
- Customer ID, Age, Gender
- Item Purchased, Category
- Purchase Amount (USD)
- Location, Size, Color, Season
- Review Rating
- Subscription Status, Shipping Type
- Discount Applied, Promo Code Used
- Previous Purchases, Payment Method
- Frequency of Purchases

## 🎨 Template Reference

This application is based on the **Sales Dashboard** template from the [Streamlit Gallery](https://streamlit.io/gallery).

### Customizations Made:
1. Added customer demographics filters (Age, Gender)
2. Added purchase-specific filters (Category, Payment Method, Season)
3. Created age group segmentation analysis
4. Added customer behavior trend analysis
5. Implemented scatter plot with customizable dimensions
6. Added data explorer with statistical summary
7. Custom styling and branding for retail analytics

## 📝 License

This project is for educational purposes.

## 👤 Author

**krypton-arch**

---

*Built with ❤️ using Streamlit, Plotly, and Pandas*
