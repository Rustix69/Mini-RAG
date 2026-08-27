# Mini RAG

Mini RAG is a complete retrieval-augmented generation application. It reads a PDF, creates vector embeddings for its content, stores the content in Qdrant, retrieves relevant chunks for a user question, and generates an answer using Gemini.

## How it works

When `main.py` is run, the application follows this flow:

1. Loads `data/document.pdf`.
2. Extracts text from all PDF pages.
3. Cleans and normalizes the extracted text.
4. Splits the text into tokens.
5. Creates overlapping chunks of 500 tokens with an overlap of 50 tokens.
6. Generates a Gemini embedding for every chunk using `gemini-embedding-001`.
7. Creates the `mini-rag` Qdrant collection if it does not exist.
8. Stores every chunk and its embedding in Qdrant.
9. Accepts a question from the user.
10. Generates an embedding for the question.
11. Searches Qdrant for the three most relevant chunks.
12. Combines the retrieved chunks into context.
13. Limits the context to 1,000 tokens.
14. Builds a prompt that instructs Gemini to answer only from the retrieved context.
15. Generates and prints the final answer using `gemini-2.5-flash`.

## Project structure

### `main.py`

The application entry point. It runs document ingestion, vector storage, retrieval, context preparation, prompt creation, and final answer generation.

### `loader.py`

Extracts text from the PDF using PyMuPDF.

### `processor.py`

Provides text-processing functions:

- `clean_text()` normalizes whitespace.
- `chunk_text()` creates overlapping token chunks.

### `embeddings.py`

Creates the Gemini client and generates embeddings using `gemini-embedding-001`.

### `qdrant_store.py`

Connects to the local Qdrant instance, creates the `mini-rag` collection when required, and stores text chunks with their vector embeddings.

### `retriever.py`

Embeds the user query, searches the Qdrant collection, and returns the most relevant chunks with their similarity scores.

### `prompt.py`

Builds the retrieved context, truncates it to a maximum token count, and creates the final question-answering prompt.

### `data/document.pdf`

The source document used by the application.

### `requirements.txt`

Contains the Python packages required by the project.

## Requirements

- Python 3
- A Gemini API key
- A Qdrant instance running locally on `localhost:6333`

## Setup

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Make sure the source PDF is available at:

```text
data/document.pdf
```

Start Qdrant locally and make sure it is available at `http://localhost:6333`.

## Run the application

```bash
./.venv/bin/python main.py
```

Enter a question when prompted. The application retrieves relevant information from the PDF and prints the generated answer.

## Notes

- The Qdrant collection name is `mini-rag`.
- The application uses cosine similarity for vector search.
- The collection is created only when it does not already exist.
- Run the script again after changing the source document to update the stored content.
- Keep `.env` private and do not commit API keys.
