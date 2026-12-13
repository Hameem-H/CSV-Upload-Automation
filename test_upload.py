import streamlit as st

st.set_page_config(page_title="Upload Diagnostic")

st.title("Streamlit Upload Test")

uploaded_file = st.file_uploader(
    "Select a TXT file",
    type=["txt"]
)

if uploaded_file is not None:
    file_bytes = uploaded_file.getvalue()

    st.success("File uploaded successfully!")

    st.write("Filename:", uploaded_file.name)
    st.write("File size:", len(file_bytes), "bytes")
    st.write("First 100 bytes:", file_bytes[:100])