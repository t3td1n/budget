
import streamlit as st
import pandas as pd
import plotly.express as px

# Initialize session state for data storage
if 'data' not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=['Date', 'Category', 'Type', 'Amount'])

st.title("Budget Tracker App")

# Input form
with st.form("entry_form"):
    date = st.date_input("Date")
    category = st.selectbox("Category", ["Salary", "Food", "Transport", "Entertainment", "Utilities", "Other"])
    entry_type = st.radio("Type", ["Income", "Expense"])
    amount = st.number_input("Amount", min_value=0.0, format="%.2f")
    submitted = st.form_submit_button("Add Entry")
    if submitted:
        new_entry = pd.DataFrame([[date, category, entry_type, amount]], columns=st.session_state.data.columns)
        st.session_state.data = pd.concat([st.session_state.data, new_entry], ignore_index=True)
        st.success("Entry added successfully!")

# Display data
st.subheader("All Entries")
st.dataframe(st.session_state.data)

# Monthly summary
if not st.session_state.data.empty:
    st.subheader("Monthly Summary")
    st.session_state.data['Month'] = pd.to_datetime(st.session_state.data['Date']).dt.to_period('M')
    summary = st.session_state.data.groupby(['Month', 'Type'])['Amount'].sum().unstack().fillna(0)
    st.bar_chart(summary)

    # Pie chart for category distribution
    st.subheader("Category Distribution")
    category_summary = st.session_state.data.groupby(['Category', 'Type'])['Amount'].sum().reset_index()
    fig = px.pie(
        category_summary,
        values='Amount',
        names='Category',
        title='Category Distribution',
        color_discrete_sequence=px.colors.sequential.Purples
    )
    st.plotly_chart(fig)
