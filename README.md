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

## 🧠 System Architecture
Gmail → n8n Workflow → Python RAG API → AI Analysis → JSON Output → n8n → Actions


---

## 🔄 Workflow Pipeline
📩 Email Received
↓
📎 Extract Attachment (n8n)
↓
🌐 Send to Python API (Webhook)
↓
🧠 RAG Engine (LangChain + Gemini)
↓
📦 Structured JSON Output
↓
📊 Store in Google Sheets
↓
⚠️ Risk Evaluation
↓
📢 Smart Notification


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

## 📂 Project Structure

ai-invoice-system/
│
├── backend/
│ ├── app.py # Flask API server
│ ├── rag_engine.py # RAG + AI logic
│ ├── requirements.txt
│ └── .env
│
├── n8n-workflow/
│ └── n8n-invoice-ai-workflow.json
│
├── sample-data/
│ └── invoice.pdf
│
└── README.md


---

## ⚙️ Setup Instructions

---

### 🔹 1. Clone Repository

```bash
git clone https://github.com/yourusername/ai-invoice-system.git
cd ai-invoice-system/backend
