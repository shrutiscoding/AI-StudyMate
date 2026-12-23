# AI StudyMate – Document Q&A and Learning Companion

AI StudyMate is a GenAI-powered learning companion that helps students learn from their own study materials. Students can upload PDF documents, ask questions, understand difficult concepts, generate summaries, practise quizzes, create flashcards, and track their learning progress.

The application is designed around Retrieval-Augmented Generation (RAG) to provide document-grounded answers with relevant source references.

## Features

### 1. PDF Document Processing
- Upload study materials in PDF format.
- Extract text and page numbers using PyMuPDF.
- Display extracted PDF content page by page.
- Handle invalid PDFs and document processing errors.
- Prepare extracted text for further document processing.

### 2. Document-Based Question Answering
- Ask questions about uploaded study materials.
- Retrieve relevant document chunks using vector similarity search.
- Generate answers using an LLM through OpenRouter.
- Display supporting document names and page numbers.
- Provide document-grounded responses.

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
- Calculate quiz scores and evaluate performance.

### 5. Learning Progress Tracking
- Save quiz scores and attempts.
- Track incorrect answers.
- Identify weak topics.
- Monitor learning progress.
- Display learning statistics through a dashboard.

### 6. Grounded AI Responses
- Generate responses using retrieved document content.
- Include source references and page numbers.
- Clearly indicate when information is unavailable in uploaded materials.
- Avoid unsupported answers.

### 7. Interactive Streamlit Frontend
- Sidebar for PDF uploading and document processing.
- Display uploaded filename, page count and processing status.
- Expandable section to view extracted PDF text page by page.
- Chat Q&A interface with a source reference section.
- Summary tab with a summary display area.
- Quiz tab with sample MCQs, answer selection and score calculation.
- Progress dashboard displaying topics covered, quiz scores and weak areas.

**Note:** The frontend currently uses sample responses and dummy learning data for features that require backend integration.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| Programming Language | Python |
| LLM API | OpenRouter |
| Embedding Model | Sentence Transformers (`all-MiniLM-L6-v2`) |
| PDF Processing | PyMuPDF |
| Text Chunking | LangChain Text Splitters |
| Vector Database | Supabase pgvector |
| Database | Supabase PostgreSQL |
| File Storage | Supabase Storage |
| Authentication | Supabase Auth |
| Configuration | Python dotenv |
| Version Control | Git and GitHub |

## System Architecture

AI StudyMate follows a Retrieval-Augmented Generation (RAG) architecture.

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

Supabase manages two types of storage.

### 1. File Storage
- Stores uploaded PDF documents.
- Uses a private storage bucket.
- Organizes files by student and document ID.

### 2. Vector Storage
- Stores extracted document chunks.
- Stores 384-dimensional embeddings.
- Maintains document IDs and page metadata.
- Supports semantic similarity search through pgvector.

Additional PostgreSQL tables will maintain document information and learning progress.

## Project Structure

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
├── AI_StudyMate_Planning_Report.pdf
│
└── utils/
    ├── __init__.py
    └── pdf_processor.py
```

## Environment Variables

Create a `.env` file in the project root and configure the following variables:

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

## Installation and Setup

### Prerequisites
- Python 3.10 or higher.
- Git.
- An OpenRouter API key.

### 1. Clone the Repository

```bash
git clone https://github.com/shrutiscoding/AI-StudyMate.git
cd AI-StudyMate
```

### 2. Create and Activate a Virtual Environment

**Windows PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy `.env.example` to `.env`.

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env
```

Edit `.env` and add your actual OpenRouter API key.

### 5. Test the OpenRouter API

```bash
python test_openrouter.py
```

A successful test should display an AI-generated response.

### 6. Run the Streamlit Application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

`http://localhost:8501`

### 7. Use the Application

1. Upload a text-based PDF using the sidebar.
2. Click **Process Document**.
3. Check the uploaded filename, page count and processing status.
4. Expand **View Extracted PDF Content** to inspect extracted text page by page.
5. Explore the Chat Q&A, Summary, Quiz and Progress Dashboard tabs.

**Note:** Scanned or image-only PDFs may not contain extractable text. OCR is not currently implemented.

## Security

- Keep API keys in environment variables.
- Never commit `.env`.
- Use private Supabase Storage buckets.
- Enable Row Level Security (RLS).
- Restrict student access to their own documents and learning records.
- Perform privileged database operations on the backend.
- Never expose Supabase secret/service-role keys in client-side code or public repositories.

## Project Status

**Completed – Up to Session 3 | DevNest.code GenAI Internship**

The following features and functionalities have been implemented and tested:

- Created the AI StudyMate project repository and Python virtual environment.
- Configured project dependencies and environment variables.
- Successfully tested OpenRouter API connectivity.
- Implemented the Streamlit application interface.
- Integrated PyMuPDF for PDF text extraction.
- Implemented page-by-page text extraction with page numbers.
- Added PDF processing error handling.
- Successfully tested PDF uploading, page detection and selectable-text extraction.
- Implemented the sidebar PDF uploader and Process Document button.
- Added uploaded filename, page count and document processing status.
- Implemented an expandable section to view extracted PDF text page by page.
- Developed the Chat Q&A interface with a source reference section.
- Added the Summary tab with a sample summary display.
- Implemented the Quiz tab with three sample multiple-choice questions.
- Added answer selection, quiz submission and score calculation.
- Developed the Progress Dashboard displaying sample topics, quiz scores and weak areas.
- Tested navigation and functionality across all four application tabs.

**Current Development Status:** Project setup, PDF processing and complete Streamlit frontend implementation are completed up to Session 3.

**Upcoming Development:**
- Text chunking and embeddings.
- Supabase PostgreSQL and pgvector integration.
- Supabase Storage integration.
- RAG-based question answering with actual source citations.
- AI-generated summaries, explanations, quizzes and flashcards.
- Persistent learning progress tracking.
- Complete application testing and deployment.


## Expected Deliverables

- Working AI StudyMate application.
- GitHub source code.
- Setup and installation instructions.
- Project planning report.
- Architecture diagram.
- Testing report.
- Demonstration video.

## Author

**Shruti Chougale**

Individual project developed as part of the **DevNest.code GenAI Internship**.

**Project:** AI StudyMate – Document Q&A and Learning Companion

**GitHub:** https://github.com/shrutiscoding/AI-StudyMate