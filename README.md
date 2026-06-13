# 🤖 AI-Powered Smart Invoice Intelligence System  
### 📧 Automated Invoice Processing + 🧠 RAG-Based AI Analysis

> A production-style system that automatically reads invoice emails, extracts financial insights using AI (RAG), and triggers intelligent actions via n8n workflows.

---

## 🚀 Project Overview

Managing invoices manually is inefficient, error-prone, and time-consuming.

This project builds a **fully automated AI-powered system** that:

- Detects invoice emails 📩  
- Extracts attached PDFs 📄  
- Understands invoice content using AI 🧠  
- Stores structured data 📊  
- Makes intelligent decisions ⚡  
- Sends smart alerts/reminders 📢  

---

## System Architecture

```mermaid
flowchart LR

A[Gmail Inbox] --> B[n8n Workflow]

B --> C[PDF Extraction]

C --> D[Flask API]

D --> E[Document Processing]

E --> F[FAISS Vector Store]

F --> G[LangChain RAG Engine]

G --> H[Google Gemini]

H --> I[Structured JSON Output]

I --> J[Google Sheets]

I --> K[Risk Analysis]

K --> L[Email Alerts]

K --> M[Business Actions]
```



---

## Workflow Execution

```text
1. Invoice Email Received

2. n8n Detects New Email

3. PDF Attachment Extracted

4. File Sent to Flask API

5. Invoice Text Processed

6. Document Embedded into FAISS

7. Relevant Context Retrieved

8. Gemini Generates Analysis

9. Structured JSON Created

10. Risk Evaluation Performed

11. Data Stored in Google Sheets

12. Notifications & Actions Triggered
```

---

## ✨ Key Features

- 📧 Automatic invoice detection via Gmail  
- 📎 PDF extraction from emails  
- 🧠 AI-powered document understanding (RAG)  
- 📊 Structured data extraction (JSON)  
- ⚠️ Risk-based classification (LOW / MEDIUM / HIGH)  
- 📈 Google Sheets integration  
- 🔔 Smart email alerts  
- 🔌 Modular architecture (easy to extend)  

---

## 🛠 Tech Stack

### 🔹 Automation
- n8n (Workflow Automation)

### 🔹 AI & Backend
- Python  
- LangChain  
- FAISS (Vector Database)  
- Gemini API (Google Generative AI)

### 🔹 Data Handling
- PyPDF (PDF processing)  
- JSON  

### 🔹 Integration
- Gmail API  
- Google Sheets API  
- Flask (API server)

---

## Project Structure

```bash
AI-Powered-Smart-Invoice-Intelligence-System/
│
├── backend/
│   ├── app.py
│   ├── rag_engine.py
│   ├── requirements.txt
│   └── .env
│
├── n8n-workflow/
│   └── n8n-invoice-ai-workflow.json
│
├── sample-data/
│   └── invoice.pdf
│
└── README.md
```


---

## ⚙️ Setup Instructions

---

### 🔹 1. Clone Repository

```bash
git clone https://github.com/yourusername/ai-invoice-system.git
cd ai-invoice-system/backend
