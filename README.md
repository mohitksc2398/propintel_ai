
# PROPINTEL AI
### AI-Powered Property Document Intelligence System

PropIntel AI is a document intelligence application designed to extract, organize, and retrieve property information from real estate brochures in PDF format.

The system combines PDF text extraction, Optical Character Recognition (OCR), structured data extraction, database management, semantic search, and Retrieval-Augmented Generation (RAG) to help users explore property information and ask questions using natural language.

---

## Project Overview

Real estate brochures contain large amounts of information about residential projects, including locations, configurations, amenities, specifications, and project details.

Manually reviewing multiple brochures can be time-consuming.

PropIntel AI aims to simplify this process by processing property brochures, extracting useful information, storing structured records, and enabling users to retrieve relevant information through an AI-powered question-answering interface.

---

## Key Features

- **PDF Document Processing:** Upload and process real estate brochures in PDF format.
- **OCR Integration:** Extract text from scanned PDF pages using Tesseract OCR.
- **Property Data Extraction:** Identify property details such as project name, developer, location, land area, towers, apartments, unit types, and amenities.
- **Database Management:** Store structured property information using SQLite and SQLAlchemy.
- **Semantic Search:** Generate text embeddings using Sentence Transformers and retrieve relevant content using FAISS.
- **RAG-Based Question Answering:** Retrieve relevant brochure information and generate contextual answers using a locally running LLM through Ollama.
- **REST API:** Provide backend endpoints using FastAPI.
- **Interactive Dashboard:** Upload brochures, explore property information, and interact with the AI assistant through a web interface.

---

## Technology Stack

### Backend Development
- Python
- FastAPI
- SQLAlchemy

### Document Processing
- PyMuPDF
- Tesseract OCR

### AI & Machine Learning
- Sentence Transformers
- FAISS
- Ollama
- Qwen 2.5 3B
- NumPy

### Database
- SQLite

### Frontend Development
- HTML
- CSS
- JavaScript

### Development Tools
- Visual Studio Code
- Git
- GitHub

---

## System Architecture

PropIntel AI follows a modular architecture consisting of document processing, information extraction, database storage, semantic retrieval, and AI-powered question answering.

### Document Processing Workflow

1. **Document Upload:** Users upload real estate brochures in PDF format through the web interface.
2. **PDF Processing:** PyMuPDF extracts selectable text from PDF pages.
3. **OCR Processing:** Tesseract OCR processes scanned pages where selectable text is unavailable or insufficient.
4. **Information Extraction:** Python-based extraction logic identifies structured property information from the extracted text.
5. **Database Storage:** SQLAlchemy stores property details, units, amenities, and document information in SQLite.
6. **Text Chunking:** Extracted document text is divided into smaller overlapping chunks while retaining page and document metadata.
7. **Embedding Generation:** Sentence Transformers converts text chunks into numerical vector representations.
8. **Vector Indexing:** FAISS stores and searches the generated embeddings for relevant document content.
9. **Question Answering:** The RAG pipeline retrieves relevant passages and supplies them to the locally running Qwen 2.5 3B model through Ollama.
10. **Response Delivery:** The generated answer is returned through FastAPI and displayed in the web interface.

### RAG Workflow

The Retrieval-Augmented Generation pipeline follows these steps:

1. Receive a user question.
2. Generate an embedding for the question.
3. Search the FAISS index for semantically similar document chunks.
4. Retrieve relevant passages with document and page metadata.
5. Pass the retrieved context and question to the LLM.
6. Generate a contextual response based on the supplied brochure information.

---

## Project Structure

```text
propintel_ai/
│
├── ai_engine/
│   ├── chunking.py
│   ├── embeddings.py
│   ├── indexer.py
│   ├── llm.py
│   ├── rag.py
│   └── vector_store.py
│
├── frontend/
│   └── index.html
│
├── main.py
├── pdf_reader.py
├── property_extractor.py
├── database.py
├── models.py
├── tables.py
├── create_tables.py
├── save_to_database.py
├── test_database.py
├── test_ocr.py
├── info.txt
├── .gitignore
└── README.md
```

### Core Module Responsibilities

| File / Module | Responsibility |
|---|---|
| `main.py` | FastAPI application and API endpoints |
| `pdf_reader.py` | PDF text extraction and OCR processing |
| `property_extractor.py` | Extracts structured property information |
| `database.py` | Database connection and session management |
| `models.py` | SQLAlchemy database models |
| `tables.py` | Database table definitions |
| `create_tables.py` | Creates database tables |
| `save_to_database.py` | Saves extracted property data |
| `ai_engine/chunking.py` | Splits document text into chunks |
| `ai_engine/embeddings.py` | Generates text embeddings |
| `ai_engine/indexer.py` | Builds the vector index |
| `ai_engine/vector_store.py` | Manages FAISS indexing and similarity search |
| `ai_engine/rag.py` | Implements retrieval-augmented question answering |
| `ai_engine/llm.py` | Integrates the local language model |
| `frontend/index.html` | Web dashboard and user interface |

---

## Prerequisites

Before running PropIntel AI, ensure the following tools are installed:

| Tool | Purpose |
|---|---|
| Python | Backend development and application execution |
| pip | Python package management |
| Tesseract OCR | Extracting text from scanned PDF pages |
| Ollama | Running the local language model |
| Git | Source code version control |

### Environment Verification

Check the installed versions:

```bash
python --version
pip --version
git --version
tesseract --version
```

### Ollama Model Setup

Install Ollama and download the model used by the application:

```bash
ollama pull qwen2.5:3b
```

Verify the model installation:

```bash
ollama list
```

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/mohitksc2398/propintel_ai.git
```

### 2. Navigate to the Project Directory

```bash
cd propintel_ai
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

For Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### 5. Install Python Dependencies

Install the project dependencies using the dependency file:

```bash
pip install -r requirements.txt
```

Note: The requirements file must be created and verified against the project's imports before this installation instruction is considered ready to use.

### 6. Start Ollama

Ensure Ollama is running locally and the required model is available:

```bash
ollama run qwen2.5:3b
```

---

## Running the Application

Start the FastAPI application from the project root:

```bash
uvicorn main:app --reload
```

Open the application in your browser:

```text
http://127.0.0.1:8000
```

FastAPI interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoints

The backend exposes the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serves the web application |
| POST | `/upload` | Uploads and processes a property brochure |
| GET | `/properties` | Retrieves the available property records |
| GET | `/properties/{property_id}` | Retrieves details of a specific property |
| POST | `/ask` | Accepts a question and returns an AI-generated response |

The interactive FastAPI documentation is available at `/docs` when the application is running.

---

## Data Processing and Retrieval

### Structured Property Extraction

The extraction module identifies property information from processed brochure text, including:

- Project name
- Developer
- Location
- Land area
- Number of towers
- Total apartments
- Unit configurations
- Amenities
- Specifications
- Source document and page references

### Vector Search

The semantic retrieval pipeline uses:

- Sentence Transformers for embedding generation.
- FAISS for vector similarity search.
- Document and page metadata for identifying retrieved content.

### AI Question Answering

The RAG pipeline retrieves relevant brochure passages and passes them to Qwen 2.5 3B through Ollama.

The LLM is instructed to answer using the supplied context and provide document and page references where available.

---

## Current Limitations

- Property information extraction currently relies on predefined patterns and keyword-based logic. Extraction accuracy may vary across different brochure formats.
- Project-name extraction includes project-specific matching logic and requires further generalization.
- The Tesseract executable path is currently configured for a Windows environment.
- OCR quality depends on the resolution and quality of the source PDF pages.
- The RAG pipeline depends on the availability of the local Ollama model and the generated FAISS index.
- Automated test coverage and production deployment configurations require further development.

---

## Future Improvements

- Generalize property extraction to support different developers and brochure formats.
- Improve extraction accuracy using more advanced document intelligence techniques.
- Add configurable environment variables for system dependencies.
- Expand automated unit and integration testing.
- Improve document retrieval and response evaluation.
- Add containerization using Docker.
- Implement CI/CD workflows using GitHub Actions.
- Explore cloud deployment and scalable document storage.
- Improve monitoring, logging, and application error handling.

---

## Author

**Mohit Sharma**

AI & Software Engineering

GitHub: https://github.com/mohitksc2398

---

## License

License information will be added when a project license is selected.
```

## Step 2 — What we have accomplished

Your README now has the complete documentation structure:

<box border radius="lg" padding={3} gap={2}>
  <row align=center justify=between>
    **README documentation checklist**
    <badge color="success">Draft complete</badge>
  </row>
  {#each ["Project overview","Key features","Technology stack","System architecture","Project structure","Prerequisites","Installation and setup","Running the application","API endpoints","Data processing and retrieval","Current limitations","Future improvements","Author and license information"] as item}
    <row align=center gap={2}>
      <icon name="check-circle-filled" color="success" size="sm"/>
      <text size="sm">{item}</text>
    </row>
  {/each}
</box>

**Important:** This is a documentation draft, not proof that every setup instruction has been tested. In particular, we still need to create and verify `requirements.txt`, check the installation commands, and eventually add real screenshots and tests.

## Step 3 — What comes after README?

Our next major task will be `requirements.txt`.

This file is important because another developer should be able to clone your GitHub repository and install the Python dependencies without manually identifying every library.

Once you have pasted and saved the complete README, tell me **Done**. We'll then inspect your existing Python imports and build the dependency file accurately.