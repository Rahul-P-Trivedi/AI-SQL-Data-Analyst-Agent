import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

from database import csv_to_sqlite
from agent import create_agent

st.set_page_config(page_title="AI SQL Data Analyst", layout="wide")

st.title("📊 AI SQL Data Analyst Agent")

# Upload CSV
uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    engine, df, table_name = csv_to_sqlite(uploaded_file)

    st.subheader("📄 Dataset Preview")
    st.dataframe(df.head())

    agent = create_agent(engine)

    query = st.text_input("Ask a question about your data:")

    if query:
        with st.spinner("Thinking..."):
            response = agent.run(query)

        st.subheader("🧠 Answer")
        st.write(response)

        # Try extracting SQL (basic)
        if "SELECT" in response.upper():
            st.subheader("🧾 Generated SQL")
            st.code(response, language="sql")

        # Visualization (basic auto-detect)
        try:
            result_df = pd.read_sql(response, engine)

            if len(result_df.columns) >= 2:
                st.subheader("📊 Visualization")

                fig = px.bar(
                    result_df,
                    x=result_df.columns[0],
                    y=result_df.columns[1]
                )
                st.plotly_chart(fig)

        except:
            pass