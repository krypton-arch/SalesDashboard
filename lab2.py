"""
Q3: Web Application for Shopping Behaviour Analysis
================================================================================
TEMPLATE REFERENCE: Streamlit Gallery - "Sales Dashboard" Template
Source: https://streamlit.io/gallery (Category: Business & Finance)

Original Template Features:
- Sidebar navigation with filters
- KPI metric cards
- Interactive charts (bar, line, scatter)
- Tab-based navigation
- Data table with download option

Customizations Made for Shopping Behaviour Analytics:
1. Added customer demographics filters (Age, Gender)
2. Added purchase-specific filters (Category, Payment Method, Season)
3. Created age group segmentation analysis
4. Added customer behavior trend analysis
5. Implemented scatter plot with customizable dimensions
6. Added data explorer with statistical summary
7. Custom styling and branding for retail analytics
================================================================================
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# ================================================================================
# PAGE CONFIGURATION (Based on Sales Dashboard Template)
# ================================================================================
st.set_page_config(
    page_title="Shopping Behaviour Dashboard",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================================================================================
# CUSTOM CSS STYLING (Enhanced from template)
# ================================================================================
st.markdown("""
<style>
    /* Main header styling */
    .main-header {
        font-size: 2.8rem;
        font-weight: 700;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        padding: 1rem 0;
        margin-bottom: 0.5rem;
    }
    
    /* Subtitle styling */
    .sub-header {
        font-size: 1.1rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    /* Metric card styling */
    [data-testid="stMetricValue"] {
        font-size: 1.8rem;
        font-weight: 600;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background-color: #f8f9fa;
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        padding: 10px 20px;
        border-radius: 8px 8px 0 0;
    }
    
    /* Footer styling */
    .footer {
        text-align: center;
        padding: 2rem;
        color: #888;
        border-top: 1px solid #eee;
        margin-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# ================================================================================
# DATA LOADING WITH CACHING (Template Pattern)
# ================================================================================
@st.cache_data
def load_data():
    """Load and preprocess shopping behaviour data"""
    df = pd.read_csv("shopping_behavior_updated.csv")
    
    # Create age groups for segmentation analysis
    bins = [0, 18, 25, 35, 45, 55, 65, 100]
    labels = ["<18", "18-24", "25-34", "35-44", "45-54", "55-64", "65+"]
    df["Age Group"] = pd.cut(df["Age"], bins=bins, labels=labels, right=False)
    
    return df

# Load the data
df = load_data()

# ================================================================================
# SIDEBAR - FILTERS & NAVIGATION (Template Component)
# ================================================================================
with st.sidebar:
    # Logo/Brand section
    st.markdown("## 🛒 Shopping Analytics")
    st.markdown("---")
    
    # Filter header
    st.markdown("### 🔍 Data Filters")
    
    # Category Filter
    st.markdown("##### 📦 Product Category")
    categories = ["All Categories"] + sorted(df["Category"].dropna().unique().tolist())
    selected_category = st.selectbox("", categories, key="category_filter", label_visibility="collapsed")
    
    # Gender Filter
    st.markdown("##### 👤 Gender")
    genders = ["All Genders"] + sorted(df["Gender"].dropna().unique().tolist())
    selected_gender = st.selectbox("", genders, key="gender_filter", label_visibility="collapsed")
    
    # Age Range Filter
    st.markdown("##### 📊 Age Range")
    min_age, max_age = int(df["Age"].min()), int(df["Age"].max())
    age_range = st.slider("", min_age, max_age, (min_age, max_age), key="age_filter", label_visibility="collapsed")
    
    # Payment Method Filter
    st.markdown("##### 💳 Payment Method")
    payments = ["All Payment Methods"] + sorted(df["Payment Method"].dropna().unique().tolist())
    selected_payment = st.selectbox("", payments, key="payment_filter", label_visibility="collapsed")
    
    # Season Filter
    st.markdown("##### 🌤️ Season")
    seasons = ["All Seasons"] + sorted(df["Season"].dropna().unique().tolist())
    selected_season = st.selectbox("", seasons, key="season_filter", label_visibility="collapsed")
    
    st.markdown("---")
    
    # Reset filters button
    if st.button("🔄 Reset All Filters", use_container_width=True):
        st.rerun()
    
    st.markdown("---")
    st.info("💡 Use filters to explore customer shopping patterns and behaviour insights.")

# ================================================================================
# APPLY FILTERS TO DATA
# ================================================================================
filtered_df = df.copy()

if selected_category != "All Categories":
    filtered_df = filtered_df[filtered_df["Category"] == selected_category]
if selected_gender != "All Genders":
    filtered_df = filtered_df[filtered_df["Gender"] == selected_gender]
if selected_payment != "All Payment Methods":
    filtered_df = filtered_df[filtered_df["Payment Method"] == selected_payment]
if selected_season != "All Seasons":
    filtered_df = filtered_df[filtered_df["Season"] == selected_season]

filtered_df = filtered_df[(filtered_df["Age"] >= age_range[0]) & (filtered_df["Age"] <= age_range[1])]

# ================================================================================
# MAIN CONTENT HEADER
# ================================================================================
st.markdown('<h1 class="main-header">🛒 Shopping Behaviour Analytics Dashboard</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Interactive analytics for customer shopping patterns • Built with Streamlit</p>', unsafe_allow_html=True)

# ================================================================================
# TAB NAVIGATION (Template Component)
# ================================================================================
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Dashboard Overview", 
    "📈 Category Analysis", 
    "📉 Behavioural Trends", 
    "🔍 Customer Insights",
    "📋 Data Explorer"
])

# ================================================================================
# TAB 1: DASHBOARD OVERVIEW - KPIs (Template Component: Metrics)
# ================================================================================
with tab1:
    st.markdown("### 📊 Key Performance Indicators")
    
    # KPI Row 1 - Primary Metrics
    kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
    
    with kpi_col1:
        total_revenue = filtered_df["Purchase Amount (USD)"].sum()
        st.metric(
            label="💰 Total Revenue",
            value=f"${total_revenue:,.0f}",
            delta=f"{len(filtered_df):,} orders"
        )
    
    with kpi_col2:
        avg_order_value = filtered_df["Purchase Amount (USD)"].mean()
        st.metric(
            label="📈 Avg Order Value",
            value=f"${avg_order_value:.2f}",
            delta="per transaction"
        )
    
    with kpi_col3:
        unique_customers = filtered_df["Customer ID"].nunique()
        st.metric(
            label="👥 Unique Customers",
            value=f"{unique_customers:,}",
            delta="in selection"
        )
    
    with kpi_col4:
        avg_rating = filtered_df["Review Rating"].mean()
        st.metric(
            label="⭐ Avg Rating",
            value=f"{avg_rating:.1f}/5",
            delta="customer satisfaction"
        )
    
    st.markdown("---")
    
    # Distribution Analysis - Using Columns (Template Layout)
    st.markdown("### 👥 Purchase Distribution by Demographics")
    
    chart_col1, chart_col2 = st.columns(2)
    
    with chart_col1:
        # Gender Distribution - Pie Chart
        with st.container(border=True):
            st.markdown("#### Gender Distribution")
            gender_data = filtered_df["Gender"].value_counts().reset_index()
            gender_data.columns = ["Gender", "Count"]
            fig_gender = px.pie(
                gender_data, 
                values="Count", 
                names="Gender",
                color_discrete_sequence=px.colors.qualitative.Set2,
                hole=0.4
            )
            fig_gender.update_traces(textposition='inside', textinfo='percent+label')
            fig_gender.update_layout(margin=dict(t=20, b=20, l=20, r=20), height=350)
            st.plotly_chart(fig_gender, use_container_width=True)
    
    with chart_col2:
        # Age Group Distribution - Bar Chart
        with st.container(border=True):
            st.markdown("#### Age Group Distribution")
            age_data = filtered_df["Age Group"].value_counts().sort_index().reset_index()
            age_data.columns = ["Age Group", "Count"]
            fig_age = px.bar(
                age_data, 
                x="Age Group", 
                y="Count",
                color="Count",
                color_continuous_scale="Blues"
            )
            fig_age.update_layout(margin=dict(t=20, b=20, l=20, r=20), height=350, showlegend=False)
            st.plotly_chart(fig_age, use_container_width=True)
    
    # Additional KPIs in Expander (Template Component: Expander)
    with st.expander("📈 View Additional Metrics", expanded=False):
        exp_col1, exp_col2, exp_col3, exp_col4 = st.columns(4)
        
        with exp_col1:
            subscribers = filtered_df[filtered_df["Subscription Status"] == "Yes"].shape[0]
            sub_rate = (subscribers / len(filtered_df) * 100) if len(filtered_df) > 0 else 0
            st.metric("🔔 Subscribers", f"{subscribers:,}", f"{sub_rate:.1f}%")
        
        with exp_col2:
            discounted = filtered_df[filtered_df["Discount Applied"] == "Yes"].shape[0]
            disc_rate = (discounted / len(filtered_df) * 100) if len(filtered_df) > 0 else 0
            st.metric("🏷️ Discounted Orders", f"{discounted:,}", f"{disc_rate:.1f}%")
        
        with exp_col3:
            promo_used = filtered_df[filtered_df["Promo Code Used"] == "Yes"].shape[0]
            promo_rate = (promo_used / len(filtered_df) * 100) if len(filtered_df) > 0 else 0
            st.metric("🎟️ Promo Usage", f"{promo_used:,}", f"{promo_rate:.1f}%")
        
        with exp_col4:
            prev_purchases = filtered_df["Previous Purchases"].mean()
            st.metric("🔄 Avg Previous Purchases", f"{prev_purchases:.1f}", "per customer")

# ================================================================================
# TAB 2: CATEGORY ANALYSIS - BAR CHARTS (Template Component)
# ================================================================================
with tab2:
    st.markdown("### 📈 Product Category Analysis")
    
    cat_col1, cat_col2 = st.columns(2)
    
    with cat_col1:
        with st.container(border=True):
            st.markdown("#### 💰 Revenue by Category")
            cat_revenue = filtered_df.groupby("Category")["Purchase Amount (USD)"].sum().reset_index()
            cat_revenue = cat_revenue.sort_values("Purchase Amount (USD)", ascending=True)
            fig_cat_rev = px.bar(
                cat_revenue, 
                x="Purchase Amount (USD)", 
                y="Category",
                orientation='h',
                color="Purchase Amount (USD)",
                color_continuous_scale="Viridis"
            )
            fig_cat_rev.update_layout(height=400, showlegend=False)
            st.plotly_chart(fig_cat_rev, use_container_width=True)
    
    with cat_col2:
        with st.container(border=True):
            st.markdown("#### 📊 Order Distribution by Category")
            cat_orders = filtered_df["Category"].value_counts().reset_index()
            cat_orders.columns = ["Category", "Orders"]
            fig_cat_orders = px.pie(
                cat_orders, 
                values="Orders", 
                names="Category",
                hole=0.4,
                color_discrete_sequence=px.colors.qualitative.Pastel
            )
            fig_cat_orders.update_layout(height=400)
            st.plotly_chart(fig_cat_orders, use_container_width=True)
    
    # Category by Season Analysis
    with st.container(border=True):
        st.markdown("#### 🌤️ Category Performance by Season")
        cat_season = filtered_df.groupby(["Category", "Season"])["Purchase Amount (USD)"].sum().reset_index()
        fig_season = px.bar(
            cat_season, 
            x="Category", 
            y="Purchase Amount (USD)",
            color="Season", 
            barmode="group",
            color_discrete_sequence=px.colors.qualitative.Set1
        )
        fig_season.update_layout(height=400, xaxis_tickangle=-45)
        st.plotly_chart(fig_season, use_container_width=True)

# ================================================================================
# TAB 3: BEHAVIOURAL TRENDS - LINE CHARTS (Template Component)
# ================================================================================
with tab3:
    st.markdown("### 📉 Customer Behavioural Trends")
    
    # Trend selector using radio buttons
    trend_option = st.radio(
        "Select Analysis Type:",
        ["📊 Age-based Trends", "🔄 Purchase Frequency", "💳 Payment Preferences"],
        horizontal=True,
        key="trend_selector"
    )
    
    if trend_option == "📊 Age-based Trends":
        trend_col1, trend_col2 = st.columns(2)
        
        with trend_col1:
            with st.container(border=True):
                st.markdown("#### Average Spend by Age")
                age_spend = filtered_df.groupby("Age")["Purchase Amount (USD)"].mean().reset_index()
                fig_age_spend = px.line(
                    age_spend, 
                    x="Age", 
                    y="Purchase Amount (USD)",
                    markers=True
                )
                fig_age_spend.update_traces(line_color='#667eea', marker=dict(size=6))
                fig_age_spend.update_layout(height=350)
                st.plotly_chart(fig_age_spend, use_container_width=True)
        
        with trend_col2:
            with st.container(border=True):
                st.markdown("#### Purchase Count by Age")
                age_count = filtered_df.groupby("Age").size().reset_index(name="Count")
                fig_age_count = px.area(
                    age_count, 
                    x="Age", 
                    y="Count",
                    color_discrete_sequence=["#764ba2"]
                )
                fig_age_count.update_layout(height=350)
                st.plotly_chart(fig_age_count, use_container_width=True)
    
    elif trend_option == "🔄 Purchase Frequency":
        freq_col1, freq_col2 = st.columns(2)
        
        with freq_col1:
            with st.container(border=True):
                st.markdown("#### Avg Spend by Shopping Frequency")
                freq_spend = filtered_df.groupby("Frequency of Purchases")["Purchase Amount (USD)"].mean().reset_index()
                fig_freq = px.bar(
                    freq_spend, 
                    x="Frequency of Purchases", 
                    y="Purchase Amount (USD)",
                    color="Purchase Amount (USD)",
                    color_continuous_scale="RdYlGn"
                )
                fig_freq.update_layout(height=350, showlegend=False)
                st.plotly_chart(fig_freq, use_container_width=True)
        
        with freq_col2:
            with st.container(border=True):
                st.markdown("#### Frequency Distribution")
                freq_dist = filtered_df["Frequency of Purchases"].value_counts().reset_index()
                freq_dist.columns = ["Frequency", "Count"]
                fig_freq_pie = px.pie(
                    freq_dist, 
                    values="Count", 
                    names="Frequency",
                    color_discrete_sequence=px.colors.qualitative.Safe
                )
                fig_freq_pie.update_layout(height=350)
                st.plotly_chart(fig_freq_pie, use_container_width=True)
    
    else:  # Payment Preferences
        pay_col1, pay_col2 = st.columns(2)
        
        with pay_col1:
            with st.container(border=True):
                st.markdown("#### Revenue by Payment Method")
                pay_rev = filtered_df.groupby("Payment Method")["Purchase Amount (USD)"].sum().reset_index()
                fig_pay = px.bar(
                    pay_rev, 
                    x="Payment Method", 
                    y="Purchase Amount (USD)",
                    color="Payment Method",
                    color_discrete_sequence=px.colors.qualitative.Dark2
                )
                fig_pay.update_layout(height=350, showlegend=False)
                st.plotly_chart(fig_pay, use_container_width=True)
        
        with pay_col2:
            with st.container(border=True):
                st.markdown("#### Payment Method Popularity")
                pay_count = filtered_df["Payment Method"].value_counts().reset_index()
                pay_count.columns = ["Payment Method", "Count"]
                fig_pay_pie = px.pie(
                    pay_count, 
                    values="Count", 
                    names="Payment Method",
                    hole=0.3,
                    color_discrete_sequence=px.colors.qualitative.Pastel2
                )
                fig_pay_pie.update_layout(height=350)
                st.plotly_chart(fig_pay_pie, use_container_width=True)

# ================================================================================
# TAB 4: CUSTOMER INSIGHTS - SCATTER PLOT (Template Component)
# ================================================================================
with tab4:
    st.markdown("### 🔍 Customer Age vs Purchase Amount Analysis")
    
    # Chart configuration sidebar
    config_col, chart_col = st.columns([1, 3])
    
    with config_col:
        with st.container(border=True):
            st.markdown("#### ⚙️ Chart Configuration")
            
            color_by = st.selectbox(
                "Color Points By:",
                ["None", "Gender", "Category", "Payment Method", "Season", "Subscription Status"],
                key="scatter_color"
            )
            
            size_by_rating = st.checkbox("Size by Rating", value=False, key="scatter_size")
            
            show_trendline = st.checkbox("Show Trendline", value=True, key="scatter_trend")
            
            opacity = st.slider("Point Opacity", 0.3, 1.0, 0.7, key="scatter_opacity")
    
    with chart_col:
        with st.container(border=True):
            color_arg = None if color_by == "None" else color_by
            size_arg = "Review Rating" if size_by_rating else None
            trend_arg = "ols" if show_trendline else None
            
            fig_scatter = px.scatter(
                filtered_df,
                x="Age",
                y="Purchase Amount (USD)",
                color=color_arg,
                size=size_arg,
                trendline=trend_arg,
                opacity=opacity,
                hover_data=["Category", "Gender", "Payment Method", "Season"],
                title="Customer Age vs Purchase Amount"
            )
            fig_scatter.update_layout(height=500)
            st.plotly_chart(fig_scatter, use_container_width=True)
    
    # Advanced Analysis in Expander
    with st.expander("📊 Advanced Analysis Views", expanded=False):
        adv_col1, adv_col2 = st.columns(2)
        
        with adv_col1:
            with st.container(border=True):
                st.markdown("#### Box Plot: Age Group vs Spend")
                fig_box = px.box(
                    filtered_df, 
                    x="Age Group", 
                    y="Purchase Amount (USD)",
                    color="Gender",
                    title="Purchase Distribution"
                )
                fig_box.update_layout(height=400)
                st.plotly_chart(fig_box, use_container_width=True)
        
        with adv_col2:
            with st.container(border=True):
                st.markdown("#### Violin Plot: Category vs Spend")
                fig_violin = px.violin(
                    filtered_df, 
                    x="Category", 
                    y="Purchase Amount (USD)",
                    color="Gender",
                    box=True,
                    title="Spend Distribution by Category"
                )
                fig_violin.update_layout(height=400, xaxis_tickangle=-45)
                st.plotly_chart(fig_violin, use_container_width=True)

# ================================================================================
# TAB 5: DATA EXPLORER (Template Component)
# ================================================================================
with tab5:
    st.markdown("### 📋 Data Explorer")
    
    explorer_col1, explorer_col2 = st.columns([3, 1])
    
    with explorer_col1:
        with st.container(border=True):
            st.markdown("#### 📊 Filtered Dataset")
            st.dataframe(filtered_df, use_container_width=True, height=400)
    
    with explorer_col2:
        with st.container(border=True):
            st.markdown("#### 📈 Data Summary")
            st.markdown(f"**Total Records:** {len(filtered_df):,}")
            st.markdown(f"**Columns:** {len(filtered_df.columns)}")
            st.markdown(f"**Age Range:** {age_range[0]} - {age_range[1]}")
            st.markdown(f"**Unique Customers:** {filtered_df['Customer ID'].nunique():,}")
            
            st.markdown("---")
            
            # Download filtered data
            csv_data = filtered_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download CSV",
                data=csv_data,
                file_name=f"shopping_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv",
                use_container_width=True
            )
    
    # Statistical Summary in Expander
    with st.expander("📊 Statistical Summary", expanded=False):
        st.dataframe(filtered_df.describe(), use_container_width=True)

# ================================================================================
# FOOTER
# ================================================================================
st.markdown("---")
st.markdown("""
<div class="footer">
    <p><strong>🛒 Shopping Behaviour Analytics Dashboard</strong></p>
    <p>Q3: Streamlit Layouts & Visualization | Template: Sales Dashboard (Streamlit Gallery)</p>
    <p>Built with ❤️ using Streamlit • Plotly • Pandas</p>
</div>
""", unsafe_allow_html=True)