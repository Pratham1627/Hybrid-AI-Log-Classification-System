import streamlit as st
import requests
import io
import pandas as pd

API_URL = "http://127.0.0.1:8000/classify/"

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

            uploaded_file.seek(0)
            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.read(),
                    "text/csv"
                )
            }

            response = requests.post(
                API_URL,
                files=files
            )

            if response.status_code == 200:
                st.success("Classification Completed Successfully!")

                df = pd.read_csv(io.BytesIO(response.content))

                # Step 4: Show total logs processed
                st.metric(
                    "Logs Processed",
                    len(df)
                )

                # Show classified results
                st.subheader("Classification Results")
                st.dataframe(df)

                # Step 5: Show label distribution
                st.subheader("Label Distribution")

                st.bar_chart(
                    df["target_label"].value_counts()
                )

                # Download button
                st.download_button(
                    label="Download Classified CSV",
                    data=response.content,
                    file_name="classified_logs.csv",
                    mime="text/csv"
                )

            else:
                st.error(
                    f"Classification failed. Status code: {response.status_code}"
                )