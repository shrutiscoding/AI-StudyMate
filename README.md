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

### 1. File Storage
- Stores uploaded PDF documents.
- Uses a private storage bucket.
- Organizes files by student and document ID.

### 2. Vector Storage
- Stores extracted document chunks.
- Stores 384-dimensional embeddings.
- Maintains document IDs and page metadata.
- Supports semantic similarity search through pgvector.

Additional PostgreSQL tables maintain document information and learning progress.

## Project Structure – Day 1

```text
AI-StudyMate/
│
├── app.py
├── test_openrouter.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── AI_StudyMate_Architecture_Diagram.png
|── AI_StudyMate_Planning_Report.pdf
└── utils/
    ├── __init__.py
    └── pdf_processor.py
```

Future phases will add chunking, embeddings, Supabase integration, RAG Q&A, quizzes, flashcards, and progress tracking.

## Environment Variables

Create a `.env` file in the project root and configure:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=openrouter/free

SUPABASE_URL=your_supabase_project_url
SUPABASE_ANON_KEY=your_supabase_publishable_key
SUPABASE_SERVICE_ROLE_KEY=your_supabase_secret_key

SUPABASE_STORAGE_BUCKET=study-materials

EMBEDDING_MODEL=all-MiniLM-L6-v2
EMBEDDING_DIMENSION=384
```

Never commit your actual `.env` file or expose secret keys. The Supabase service role key must only be used on the trusted backend.

## Day 1 Setup and Installation

### Prerequisites
- Python 3.10 or higher.
- An OpenRouter API key.

### 1. Clone the repository

```bash
git clone https://github.com/shrutiscoding/AI-StudyMate.git
cd AI-StudyMate
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and add your actual OpenRouter API key.

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env
```

Then edit `.env` and add your actual API key.

### 5. Test the OpenRouter API

```bash
python test_openrouter.py
```

A successful test should display an AI-generated response.

### 6. Run the Streamlit application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

`http://localhost:8501`

Upload a text-based PDF to view extracted text page by page.

**Note on scanned PDFs:** OCR is not implemented in Day 1. Scanned or image-only PDFs may not contain extractable text. The application displays an appropriate warning.

## Security

- Keep API keys in environment variables.
- Never commit `.env`.
- Use private Supabase Storage buckets.
- Enable Row Level Security (RLS).
- Restrict student access to their own documents and learning records.
- Perform privileged database operations on the backend.
- Never expose Supabase secret/service-role keys in client-side code or public repositories.

## Project Status

**Day 1 Completed – DevNest.code GenAI Internship**

- Project folder and Python virtual environment setup.
- OpenRouter API connectivity test completed successfully.
- Basic Streamlit PDF upload interface implemented.
- PyMuPDF page-by-page text extraction implemented.
- PDF page numbering and error handling implemented.
- PDF upload and detection of a 14-page document tested successfully.
- Text extraction verification with a selectable-text PDF is pending.

**Upcoming Phases:**
- Text chunking and embeddings.
- Supabase PostgreSQL and pgvector integration.
- RAG-based question answering with citations.
- Summaries, quizzes, and flashcards.
- Learning progress tracking.

## Expected Deliverables

- Working AI StudyMate application.
- GitHub source code.
- Setup and installation instructions.
- Project documentation.
- Architecture diagram.
- Testing report.
- Short demonstration video.

## Author

Developed as an individual project as part of the DevNest.code GenAI Internship.

**Project:** AI StudyMate – Document Q&A and Learning Companion