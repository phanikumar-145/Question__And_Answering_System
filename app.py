import os
import streamlit as st
from rag import process_pdf, get_answer

# App title
st.title("📄 Document Question Answering System (RAG)")

# Ensure uploads folder exists
os.makedirs("uploads", exist_ok=True)

# Upload PDF
uploaded_file = st.file_uploader("Upload your PDF", type="pdf")

if uploaded_file:
    file_path = f"uploads/{uploaded_file.name}"

    # Save file
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("✅ PDF uploaded successfully!")

    # Process button
    if st.button("🔄 Process PDF"):
        process_pdf(file_path)
        st.success("✅ PDF processed successfully! You can now ask questions.")

# Question input
question = st.text_input("💬 Ask a question from the document:")

# Get answer button
if st.button("🤖 Get Answer"):
    if question:
        answer = get_answer(question)
        st.write("### 📌 Answer:")
        st.write(answer)
    else:
        st.warning("⚠️ Please enter a question.")