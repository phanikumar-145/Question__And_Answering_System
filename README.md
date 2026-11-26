# Document Question Answering System Using RAG

A Retrieval-Augmented Generation application that allows users to upload PDF documents and ask questions based on their content. The system retrieves relevant information from the uploaded document and uses a Large Language Model to generate answers based on the retrieved context.

## Project Overview

Reading and searching through large PDF documents manually can be time-consuming. This project simplifies the process by allowing users to upload a PDF and ask questions directly.

The application uses Retrieval-Augmented Generation (RAG), which combines document retrieval with Large Language Models to provide context-based answers.

Users can upload a PDF, process its contents, and ask questions through an interactive Streamlit interface.

## Key Features

- Upload PDF documents through the Streamlit interface.
- Extract text from PDF documents.
- Split document content into smaller text chunks.
- Generate embeddings using a Hugging Face embedding model.
- Store document embeddings in a FAISS vector database.
- Retrieve relevant document content based on user questions.
- Generate answers using the Groq API and Llama 3.1 model.
- Answer questions using the uploaded document's context.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive user interface |
| LangChain | RAG pipeline development |
| PyPDFLoader | PDF document loading |
| RecursiveCharacterTextSplitter | Text splitting |
| Hugging Face | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| FAISS | Vector storage and similarity search |
| Groq API | LLM integration |
| Llama 3.1 8B Instant | Answer generation |
| Python-dotenv | Environment variable management |

## System Architecture

```text
             User
              |
              v
       Streamlit Interface
              |
              v
         Upload PDF
              |
              v
         PyPDFLoader
              |
              v
       Extract Document Text
              |
              v
       Text Chunking
              |
              v
       Hugging Face Embeddings
              |
              v
       FAISS Vector Database
              |
              v
        User Question
              |
              v
       Similarity Retrieval
              |
              v
       Relevant Document Context
              |
              v
          Groq LLM
              |
              v
       Llama 3.1 Model
              |
              v
        Generated Answer
              |
              v
       Display in Streamlit
```

## Project Structure

```text
Question__And_Answering_System/
|
|-- app.py
|-- rag.py
|-- requirements.txt
|-- sample.pdf
|-- uploads/
|-- .env
|-- __pycache__/
```

### Main Files

**app.py**

Contains the Streamlit frontend. It allows users to upload PDF files, process documents, enter questions, and view generated answers.

**rag.py**

Contains the RAG implementation, including PDF loading, text splitting, embedding generation, FAISS vector storage, document retrieval, and LLM-based answer generation.

**requirements.txt**

Contains the Python dependencies required by the application.

**sample.pdf**

A sample PDF document that can be used for testing.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/phanikumar-145/Question__And_Answering_System.git
```

Navigate to the project directory:

```bash
cd Question__And_Answering_System
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

The current implementation also imports additional LangChain integration packages. If they are not already installed, install them using:

```bash
pip install langchain-groq langchain-huggingface langchain-text-splitters
```

### 4. Configure Environment Variables

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your actual Groq API key.

Do not upload your API key to GitHub.

### 5. Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

## How to Use the Application

1. Open the Streamlit application.
2. Upload a PDF document.
3. Click the Process PDF button.
4. Wait for the document processing to complete.
5. Enter a question related to the uploaded document.
6. Click the Get Answer button.
7. View the generated answer.

## Example Questions

After uploading a document, try questions such as:

```text
What is the main topic of this document?
```

```text
Explain the important points discussed in the document.
```

```text
What are the key findings mentioned in the document?
```

```text
Summarize the document in simple language.
```

```text
What are the important definitions in this document?
```

The answers depend on the content of the uploaded PDF.

## Understanding the RAG Workflow

### 1. Document Loading

The PyPDFLoader component reads the uploaded PDF and extracts its text.

### 2. Text Splitting

RecursiveCharacterTextSplitter divides the extracted content into smaller chunks.

The current implementation uses:

- Chunk size: 1000 characters
- Chunk overlap: 200 characters

This helps preserve context between neighboring chunks.

### 3. Embedding Generation

The Hugging Face model `all-MiniLM-L6-v2` converts text chunks into numerical vector representations called embeddings.

### 4. Vector Database

FAISS stores the generated embeddings and helps retrieve relevant document chunks based on similarity to the user's question.

### 5. Retrieval

When a user asks a question, the retriever searches the FAISS vector database and selects relevant document content.

### 6. Answer Generation

The retrieved context and user question are passed to the Llama 3.1 model through the Groq API.

The model generates an answer using the supplied document context.

## Important Implementation Details

- The application uses an in-memory FAISS vector database.
- The PDF processing and question-answering logic are implemented in `rag.py`.
- The application uses a LangChain expression-language pipeline to connect retrieval, prompt formatting, and LLM response generation.
- The prompt instructs the model to answer based only on the retrieved context.
- A PDF must be processed before questions can be answered.

## Future Improvements

- Support multiple PDF uploads in one session.
- Display page references and source citations with answers.
- Add conversation history for follow-up questions.
- Improve document processing and error handling.
- Support Word documents and text files.
- Add persistent vector database storage.
- Improve the user interface with a chat-based experience.
- Add document-level search and retrieval evaluation.

## Author

**Phani Kumar**

AI/ML and Generative AI Developer

GitHub: https://github.com/phanikumar-145

## Project Purpose

This project demonstrates practical implementation of Retrieval-Augmented Generation, document processing, semantic search, vector databases, embeddings, and Large Language Model integration using Python and LangChain.
