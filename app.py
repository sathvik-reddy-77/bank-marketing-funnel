"""
Bank Marketing Funnel Analysis Dashboard
Interactive Streamlit app for analyzing marketing conversion data
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src.data_processor import BankMarketingDataProcessor
from src.analytics import FunnelAnalytics

# Page config
st.set_page_config(
    page_title="Bank Marketing Funnel Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Bank Marketing Funnel Analysis")
st.markdown("Analyze customer conversion, identify drop-offs, and optimize marketing strategy")

# Load data
@st.cache_data
def load_data():
    processor = BankMarketingDataProcessor('data/bank-additional.csv')
    processor.load_data()
    processor.prepare_for_analysis()
    return processor

processor = load_data()
df_full = processor.df

# Sidebar filters
st.sidebar.header("🔍 Filters")

contact_options = ['All'] + sorted(df_full['contact'].unique().tolist())
selected_contact = st.sidebar.selectbox("Contact Type", contact_options)

age_min, age_max = st.sidebar.slider(
    "Age Range",
    min_value=int(df_full['age'].min()),
    max_value=int(df_full['age'].max()),
    value=(int(df_full['age'].min()), int(df_full['age'].max()))
)

education_options = sorted(df_full['education'].unique().tolist())
selected_education = st.sidebar.multiselect("Education Level", education_options, default=education_options)

job_options = sorted(df_full['job'].unique().tolist())
selected_jobs = st.sidebar.multiselect("Job Type", job_options, default=job_options)

# Apply filters
df = processor.get_filtered_data(
    contact_type=None if selected_contact == 'All' else selected_contact,
    age_min=age_min,
    age_max=age_max,
    education=selected_education if len(selected_education) < len(education_options) else None,
    job=selected_jobs if len(selected_jobs) < len(job_options) else None
)

analytics = FunnelAnalytics(df)
metrics = analytics.get_overall_metrics()

# Top metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("📋 Total Contacts", f"{metrics['total_contacts']:,}")
col2.metric("✅ Conversions", f"{metrics['conversions']:,}")
col3.metric("🎯 Conversion Rate", f"{metrics['conversion_rate']}%")
col4.metric("📉 Drop-off Rate", f"{metrics['dropoff_rate']}%")

st.divider()

# Section 1: Funnel Overview
st.subheader("1️⃣ Conversion Funnel Overview")
col1, col2 = st.columns(2)

with col1:
    funnel_fig = go.Figure(go.Funnel(
        y=["Total Contacts", "Engaged (Duration > 0)", "Converted"],
        x=[
            metrics['total_contacts'],
            int(len(df[df['duration'] > 0])),
            metrics['conversions']
        ],
        textinfo="value+percent initial",
        marker_color=["#636EFA", "#EF553B", "#00CC96"]
    ))
    funnel_fig.update_layout(title="Marketing Funnel", height=350)
    st.plotly_chart(funnel_fig, use_container_width=True)

with col2:
    pie_fig = px.pie(
        values=[metrics['conversions'], metrics['dropoff']],
        names=['Converted', 'Did Not Convert'],
        color_discrete_sequence=['#00CC96', '#EF553B'],
        title="Overall Conversion Split"
    )
    pie_fig.update_layout(height=350)
    st.plotly_chart(pie_fig, use_container_width=True)

st.divider()

# Section 2: Contact Method
st.subheader("2️⃣ Contact Method Performance")
contact_data = analytics.get_contact_method_analysis()

col1, col2 = st.columns(2)
with col1:
    fig = px.bar(contact_data, x='contact', y='conversion_rate',
                 color='contact', title="Conversion Rate by Contact Method",
                 labels={'conversion_rate': 'Conversion Rate (%)', 'contact': 'Contact Method'},
                 color_discrete_sequence=px.colors.qualitative.Set2)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig2 = px.bar(contact_data, x='contact', y=['conversions', 'total'],
                  barmode='group', title="Volume by Contact Method",
                  labels={'value': 'Count', 'contact': 'Contact Method'})
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# Section 3: Campaign Touches
st.subheader("3️⃣ Campaign Touches & Diminishing Returns")
touches_data = analytics.get_campaign_touches_analysis()

fig = px.line(touches_data, x='campaign_touches', y='conversion_rate',
              markers=True, title="Conversion Rate by Number of Campaign Contacts",
              labels={'campaign_touches': 'Number of Contacts', 'conversion_rate': 'Conversion Rate (%)'},
              color_discrete_sequence=['#636EFA'])
fig.add_vline(x=3, line_dash="dash", line_color="red",
              annotation_text="Optimal cutoff (~3 touches)")
st.plotly_chart(fig, use_container_width=True)

st.divider()

# Section 4: Demographics
st.subheader("4️⃣ Customer Demographics Analysis")
tab1, tab2, tab3, tab4 = st.tabs(["Age", "Education", "Job Type", "Call Duration"])

with tab1:
    age_data = analytics.get_age_group_analysis()
    if not age_data.empty:
        fig = px.bar(age_data, x='age_group', y='conversion_rate',
                     color='conversion_rate', title="Conversion Rate by Age Group",
                     labels={'age_group': 'Age Group', 'conversion_rate': 'Conversion Rate (%)'},
                     color_continuous_scale='Blues')
        st.plotly_chart(fig, use_container_width=True)

with tab2:
    edu_data = analytics.get_education_analysis()
    fig = px.bar(edu_data, x='education', y='conversion_rate',
                 color='conversion_rate', title="Conversion Rate by Education",
                 labels={'education': 'Education Level', 'conversion_rate': 'Conversion Rate (%)'},
                 color_continuous_scale='Greens')
    fig.update_xaxes(tickangle=45)
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    job_data = analytics.get_job_analysis()
    fig = px.bar(job_data, x='job', y='conversion_rate',
                 color='conversion_rate', title="Conversion Rate by Job Type",
                 labels={'job': 'Job Type', 'conversion_rate': 'Conversion Rate (%)'},
                 color_continuous_scale='Purples')
    fig.update_xaxes(tickangle=45)
    st.plotly_chart(fig, use_container_width=True)

with tab4:
    dur_data = analytics.get_duration_analysis()
    if not dur_data.empty:
        fig = px.bar(dur_data, x='duration_group', y='conversion_rate',
                     color='conversion_rate', title="Conversion Rate by Call Duration",
                     labels={'duration_group': 'Call Duration', 'conversion_rate': 'Conversion Rate (%)'},
                     color_continuous_scale='Oranges')
        st.plotly_chart(fig, use_container_width=True)

st.divider()

# Section 5: Monthly Trends
st.subheader("5️⃣ Monthly Campaign Performance")
month_data = analytics.get_month_analysis()
fig = px.bar(month_data, x='month', y=['conversions', 'total'],
             barmode='group', title="Monthly Contact Volume vs Conversions",
             labels={'value': 'Count', 'month': 'Month'})
st.plotly_chart(fig, use_container_width=True)

st.divider()

# Section 6: Key Recommendations
st.subheader("6️⃣ 🎯 Key Recommendations")

col1, col2, col3 = st.columns(3)
with col1:
    st.info("📱 **Switch to Cellular**\n\nCellular contacts consistently outperform telephone. Reallocate budget to cellular outreach.")
with col2:
    st.warning("⚠️ **Cap at 3-4 Touches**\n\nConversion rates drop sharply after 3-4 contacts. Stop wasting budget on over-contacted leads.")
with col3:
    st.success("⏱️ **Focus on Call Quality**\n\nLonger calls = higher conversions. Train agents to extend meaningful conversations.")

st.divider()

# Export
st.subheader("📥 Export Data")
csv = df.to_csv(index=False)
st.download_button("📊 Download Filtered Data (CSV)", csv, "bank_marketing_analysis.csv", "text/csv")
