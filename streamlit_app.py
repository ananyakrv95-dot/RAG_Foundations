from pathlib import Path
import shutil
import streamlit as st

from config import PATH_DATA_DIR, PATH_STORAGE_DIR
from rag_pipeline import answer_question, create_rag_pipeline

st.set_page_config(
    page_title="Document RAG",
    page_icon="📚",
)

st.title("📚 Document RAG")
st.caption("Upload documents and ask questions about them.")

if "pipeline" not in st.session_state:
    st.session_state.pipeline = None


uploaded_files = st.file_uploader(
    "Upload PDF or Text files",
    type=["pdf", "txt"],
    accept_multiple_files=True, 
)

if st.button("Process Documents"):
    
    if not uploaded_files:
        st.warning("Please upload at least one file.")
    else:
        # Save files inside the existing data folder
        for uploaded_file in uploaded_files:
            safe_file_name = Path(uploaded_file.name).name
            file_path = PATH_DATA_DIR / safe_file_name

            file_path.write_bytes(
                uploaded_file.getbuffer()
            )
        
        # Remove the previous vector index because
        # new documents have been added
        shutil.rmtree(
            PATH_STORAGE_DIR,
            ignore_errors=True,
        )

        try:
            with st.spinner("Processing Documents..."):
                st.session_state.pipeline = create_rag_pipeline()
                st.success("Documents processed successfully.")
        except Exception as error:
            st.session_state.pipeline = None
            st.error(f"Unable to process documents: {error}")

    if st.session_state.pipeline is not None:

        question = st.text_input(
            "Ask a question about documents"
        )

        if st.button("Ask"):
            if not question.strip():
                st.warning("Please enter a question.")
            else:
                try:
                    with st.spinner("Searching Documents..."):
                        answer, sources = answer_question(
                            pipeline=st.session_state.pipeline,
                            question=question,
                        )
                    
                    st.subheader("Answer")
                    st.write(answer)


                    if sources:
                        st.caption(
                             "Sources: " + ", ".join(sources)
                        )
                except Exception as error:
                    st.error(
                         f"Unable to answer the question: {error}"
                    )
                   
                    

