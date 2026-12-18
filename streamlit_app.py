import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/api"

st.set_page_config(page_title="AI Document Summarizer", page_icon="📄", layout="wide")
st.title("AI Document Summarizer & Q&A")
st.caption("Upload documents (PDF, DOCX, TXT) and ask questions powered by FAISS + Gemini.")

with st.sidebar:
    st.header("1. Upload Document")
    uploaded_file = st.file_uploader("Choose a file", type=["pdf", "docx", "doc", "txt"])

    if uploaded_file is not None:
        if st.button("Upload & Index", use_container_width=True):
            with st.spinner("Processing and indexing document..."):
                files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                try:
                    res = requests.post(f"{API_URL}/upload", files=files, timeout=120)
                    if res.status_code == 200:
                        st.success(f"Indexed: {uploaded_file.name}")
                    else:
                        st.error(res.json().get("detail", "Upload failed."))
                except Exception as e:
                    st.error(f"Connection error: {e}")

tab1, tab2 = st.tabs(["Ask Questions (RAG)", "Summarize Document"])

with tab1:
    st.subheader("Ask a question about your documents")
    query = st.text_input("Your question:", placeholder="e.g., What are the key takeaways?")
    if st.button("Get Answer"):
        if not query.strip():
            st.warning("Please enter a question.")
        else:
            with st.spinner("Searching documents and generating answer..."):
                try:
                    res = requests.post(f"{API_URL}/query", data={"query": query}, timeout=60)
                    if res.status_code == 200:
                        data = res.json()
                        st.markdown("### Answer")
                        st.write(data.get("answer", ""))

                        st.download_button(
                            label="Download Q&A (JSON)",
                            data=res.text,
                            file_name="qa_result.json",
                            mime="application/json"
                        )

                        with st.expander("View Retrieved Context Chunks"):
                            for i, doc in enumerate(data.get("context", []), 1):
                                st.markdown(f"**Chunk {i}:**")
                                st.write(doc.get("text", ""))
                                st.divider()
                    else:
                        st.error("Failed to get answer from API.")
                except Exception as e:
                    st.error(f"Connection error: {e}")

with tab2:
    st.subheader("Generate a summary")
    sum_prompt = st.text_input("Summary instruction:", value="Summarize the key points of the document clearly.")
    if st.button("Summarize"):
        with st.spinner("Generating summary..."):
            try:
                res = requests.post(f"{API_URL}/summarize", data={"query": sum_prompt}, timeout=60)
                if res.status_code == 200:
                    summary_text = res.json().get("summary", "")
                    st.markdown("### Summary")
                    st.write(summary_text)

                    pdf_res = requests.post(
                        f"{API_URL}/download/pdf",
                        data={"content": summary_text, "title": "Document Summary"},
                        timeout=60
                    )
                    if pdf_res.status_code == 200:
                        st.download_button(
                            label="Download Summary (PDF)",
                            data=pdf_res.content,
                            file_name="document_summary.pdf",
                            mime="application/pdf"
                        )
                else:
                    st.error("Failed to generate summary.")
            except Exception as e:
                st.error(f"Connection error: {e}")