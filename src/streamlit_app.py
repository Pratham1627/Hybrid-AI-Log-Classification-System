import sys
import os
import streamlit as st
st.set_option('server.maxUploadSize', 50)
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from classify import classify
import pandas as pd



# Page configuration (must be before other Streamlit UI code)
st.set_page_config(
    page_title="Hybrid AI Log Classification System",
    page_icon="🤖",
    layout="wide"
)

st.title("Hybrid AI Log Classification System")

st.markdown(
    "Upload a CSV file containing logs and classify them using Regex, ML, and LLM-based routing."
)

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type = ["csv"]
)

if uploaded_file:
    st.success(f"Uploaded: {uploaded_file.name}")

    # Issue 1 fix — preview
    df_preview = pd.read_csv(uploaded_file)
    st.subheader("Uploaded Data Preview")
    st.dataframe(df_preview.head())
    uploaded_file.seek(0)

    # Issue 2 fix — column validation
    if "source" not in df_preview.columns or "log_message" not in df_preview.columns:
        st.error("CSV must have 'source' and 'log_message' columns.")
        st.stop()

    if st.button("Classify Logs"):
        with st.spinner("Classifying logs..."):
            df_preview["target_label"] = classify(list(zip(df_preview["source"], df_preview["log_message"])))

            st.success("Classification Completed Successfully!")
            st.metric("Logs Processed", len(df_preview))
            st.subheader("Classification Results")
            st.dataframe(df_preview)
            st.subheader("Label Distribution")
            st.bar_chart(df_preview["target_label"].value_counts())

            csv = df_preview.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="Download Classified CSV",
                data=csv,
                file_name="classified_logs.csv",
                mime="text/csv"
            )
