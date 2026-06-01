# 📄 PDF Q&A: PDF-Contextualized Conversational Agent

An interactive, context-bound command-line assistant designed to extract, analyze, and answer questions based **strictly** on the content of a target PDF document. Powered by **`gpt-4o-mini`** and built with **`PyMuPDF (fitz)`** for highly robust text extraction.

---

## ✨ Features

- **📑 Smart PDF Extraction:** Scans and compiles text across all pages in the PDF file quickly.
- **🛡️ Large PDF Optimization:** Automatically monitors and trims inputs exceeding 15,000 characters to keep interactions fast and cost-effective.
- **🔒 Grounded Context:** Restricts the model's responses to the uploaded PDF context using a strict system prompt to minimize hallucination.
- **💬 Interactive Dialogue:** Engage in a continuous conversational thread over the document right inside your command-line interface.

---

## 📂 Directory Structure

```text
pdf_qa/
├── .env                # Environment variables (OpenAI API key)
├── .gitignore          # Git exclusion rules
├── main.py             # Main interactive shell loader and CLI logic
├── util.py             # Functions for PDF extraction and system prompt building
└── docs/               # Local folder to place your PDFs for scanning
```

---

## 🛠️ Setup & Running

### 1. Install Dependencies
Ensure you have the required PDF and OpenAI libraries installed:
```bash
pip install pymupdf openai python-dotenv
```

### 2. Configure Environment Variables
Confirm you have a `.env` file containing your OpenAI credential:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Start Document Question Answering
Pass the target PDF path as an argument to the main executable:
```bash
python main.py <path_to_pdf_file>
```

#### Example:
```bash
python main.py docs/sample_manual.pdf
```

---

## 💡 How it Works

1. **Extraction:** The app opens the specified PDF file and compiles page-by-page text extracts into a singular Python string using PyMuPDF (`fitz`).
2. **Constraint Boundary:** Wraps the document text within a specialized system prompt instruct:
   > *"You are a helpful assistant. Answer questions based only on the following document content..."*
3. **Interactive Q&A Session:** Starts a loop in your shell. Type your questions under `You: ` and read the AI's grounded answer. Type **`exit`** to end the session.
