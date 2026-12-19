# AI StudyMate – Document Q&A and Learning Companion

AI StudyMate is a GenAI-powered learning companion that helps students learn from their own study materials. Students can upload PDF documents, ask questions, understand difficult concepts, generate summaries, practise quizzes, create flashcards, and track their learning progress.

The application uses Retrieval-Augmented Generation (RAG) to provide document-grounded answers with source references.

## Features

### 1. PDF Document Processing
- Upload study materials in PDF format.
- Extract text and page numbers using PyMuPDF.
- Split extracted text into meaningful chunks.
- Generate embeddings for semantic search.

### 2. Document-Based Question Answering
- Ask questions about uploaded study materials.
- Retrieve relevant document chunks using vector similarity search.
- Generate answers using an LLM through OpenRouter.
- Display supporting document names and page numbers.

### 3. Explanations and Summaries
- Explain difficult concepts in simple language.
- Generate topic-wise summaries.
- Provide important points for quick revision.
- Include examples based on uploaded content.

### 4. Quizzes and Flashcards
- Generate multiple-choice questions (MCQs).
- Generate short-answer questions.
- Provide correct answers and explanations.
- Create flashcards for revision.

### 5. Learning Progress Tracking
- Save quiz scores and attempts.
- Track incorrect answers.
- Identify weak topics.
- Monitor learning progress.

### 6. Grounded AI Responses
- Generate responses using retrieved document content.
- Include source references and page numbers.
- Clearly indicate when information is unavailable in uploaded materials.
- Avoid unsupported answers.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| Programming Language | Python |
| LLM API | OpenRouter |
| Embedding Model | Sentence Transformers (all-MiniLM-L6-v2) |
| PDF Processing | PyMuPDF |
| Text Chunking | LangChain Text Splitters |
| Vector Database | Supabase pgvector |
| Database | Supabase PostgreSQL |
| File Storage | Supabase Storage |
| Configuration | Python dotenv |

## System Architecture

1. Student uploads a PDF through the Streamlit interface.
2. PyMuPDF extracts text and page metadata.
3. Extracted text is divided into meaningful chunks.
4. Sentence Transformers generates embeddings.
5. Text chunks and embeddings are stored in Supabase PostgreSQL using pgvector.
6. Original PDF files are stored in Supabase Storage.
7. Student submits a question.
8. The question is converted into an embedding.
9. Supabase performs vector similarity search to retrieve relevant chunks.
10. Retrieved context is sent to the OpenRouter LLM.
11. The LLM generates a grounded response with source references.
12. Quiz results and learning progress are saved in Supabase.

## Database Design

Supabase manages two types of storage:

**1. File Storage**
- Stores uploaded PDF documents.
- Uses a private storage bucket.
- Organizes files by student and document ID.

**2. Vector Storage**
- Stores extracted document chunks.
- Stores 384-dimensional embeddings.
- Maintains document IDs and page metadata.
- Supports semantic similarity search through pgvector.

Additional PostgreSQL tables maintain document information and learning progress.

<<<<<<< HEAD
## Project Structure (Current Day 1 Build)
=======
## Project Structure
>>>>>>> e5cfbbce267773e550bfb9b71fdf51e190e03a45

```text
AI-StudyMate/
│
<<<<<<< HEAD
├── app.py                                # Day 1 Streamlit UI (PDF upload & page-by-page text)
├── test_openrouter.py                    # Standalone OpenRouter API connectivity test
├── requirements.txt                      # Day 1 Python dependencies
├── .env.example                          # Environment variable template (placeholders only)
├── .gitignore                            # Excludes .env, venv/, caches, logs, temp files
├── README.md                             # Project overview & Day 1 setup instructions
├── AI_StudyMate_Planning_Report.pdf      # First Review planning report
├── AI_StudyMate_Architecture_Diagram.png # Labelled system architecture diagram
├── FIRST_REVIEW_CHECKLIST.pdf            # First Review audit checklist
│
└── utils/
    ├── __init__.py                       # Utility package exports
    └── pdf_processor.py                  # PyMuPDF (fitz) page-by-page text extractor
```

*(Future phases will add chunking, embeddings, Supabase integration, RAG Q&A, quizzes, flashcards, and progress tracking, along with `database/schema.sql` and automated `tests/`.)*

=======
├── app/
│   └── README.md
│
├── database/
│   └── schema.sql
│
├── docs/
│   ├── planning-report.pdf
│   └── architecture.md
│
├── tests/
│   └── README.md
│
├── .env.example
├── .gitignore
└── README.md
```

>>>>>>> e5cfbbce267773e550bfb9b71fdf51e190e03a45
## Environment Variables

Create a `.env` file in the project root and configure the following variables:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=your_selected_model

SUPABASE_URL=your_supabase_project_url
SUPABASE_ANON_KEY=your_supabase_publishable_key
SUPABASE_SERVICE_ROLE_KEY=your_supabase_secret_key

SUPABASE_STORAGE_BUCKET=study-materials

EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
EMBEDDING_DIMENSION=384
```

Never commit your actual `.env` file or expose secret keys.

<<<<<<< HEAD
## Day 1 Setup and Installation

### Prerequisites
- Python 3.10 or higher
- An OpenRouter API key (free tier supported via `openrouter/free`)

### 1. Clone the repository
```bash
git clone https://github.com/shrutiscoding/AI-StudyMate.git
cd AI-StudyMate
```

### 2. Create and activate a virtual environment
**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Day 1 dependencies
```bash
pip install -r requirements.txt
```

Included Day 1 packages:
- `streamlit` – Web interface for uploading PDFs and displaying extracted text
- `PyMuPDF` – PDF text extraction with 1-based page numbers (`fitz`)
- `python-dotenv` – Loads environment variables from `.env`
- `requests` – Sends test requests to the OpenRouter API

### 4. Configure environment variables
Copy `.env.example` to `.env` and add your actual OpenRouter API key:
```bash
OPENROUTER_API_KEY=your_actual_api_key
OPENROUTER_MODEL=openrouter/free
```
Never commit `.env` or share real API keys.

### 5. Run the OpenRouter API test
```bash
python test_openrouter.py
```

### 6. Run the Streamlit application
```bash
streamlit run app.py
```
Open the local URL displayed in your terminal (usually `http://localhost:8501`), upload a text-based PDF, and review the extracted text page by page (`Page 1:`, `Page 2:`, ...).

> **Note on scanned PDFs:** OCR is not implemented in Day 1. If a PDF contains no selectable text (for example, a scanned or image-only PDF), the app displays a clear warning instead of pretending OCR ran.
=======
## Installation

Project implementation and installation instructions will be finalized after the initial architecture review.

Proposed setup:

1. Clone the repository.
2. Create a Python virtual environment.
3. Install project dependencies.
4. Configure environment variables.
5. Connect the application to Supabase.
6. Run the Streamlit application.
>>>>>>> e5cfbbce267773e550bfb9b71fdf51e190e03a45

## Security

- Keep API keys in environment variables.
- Use private Supabase Storage buckets.
- Enable Row Level Security (RLS).
- Restrict student access to their own documents and learning records.
- Perform privileged database operations on the backend.

## Project Status

<<<<<<< HEAD
**Day 1 Completed (DevNest.code GenAI Internship):** Project setup, virtual environment, OpenRouter API test script, and basic Streamlit PDF upload + PyMuPDF page-by-page text extraction app.  
**Upcoming Phases:** Text chunking, MiniLM embeddings, Supabase PostgreSQL + pgvector storage, RAG Q&A with citations, summaries, quizzes, flashcards, and progress tracking.
=======
Planning and architecture phase – DevNest.code GenAI Internship.
>>>>>>> e5cfbbce267773e550bfb9b71fdf51e190e03a45

## Expected Deliverables

- Working AI StudyMate application.
- GitHub source code.
- Setup and installation instructions.
- Project documentation.
- Architecture diagram.
- Testing report.
- Short demonstration video.

## Author

Developed as part of the DevNest.code GenAI Internship.

**Project:** AI StudyMate – Document Q&A and Learning Companion