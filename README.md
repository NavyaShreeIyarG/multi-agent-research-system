![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)

![LangChain](https://img.shields.io/badge/LangChain-AI-green)

![Gemini](https://img.shields.io/badge/Google-Gemini-orange)

![Streamlit](https://img.shields.io/badge/Streamlit-WebApp-red?logo=streamlit)

![License](https://img.shields.io/badge/License-MIT-brightgreen)

# 🤖 AI Powered Multi-Agent Research Assistant

An AI-powered Multi-Agent Research System that performs live web research, extracts information from multiple trusted sources, summarizes findings using Google Gemini, generates professional research reports, evaluates report quality using an AI Critic Agent, and exports reports in Markdown and PDF formats through an interactive Streamlit web application.

---

# 📚 Table of Contents

- [📌 Project Overview](#-project-overview)
- [🚀 Features](#-features)
- [🏗️ System Architecture](#️-system-architecture)
- [📂 Project Structure](#-project-structure)
- [🛠️ Tech Stack](#️-tech-stack)
- [⚙️ Installation Guide](#️-installation-guide)
- [🔄 Application Workflow](#-application-workflow)
- [📸 Screenshots](#-screenshots)
- [📊 Example Research Topics](#-example-research-topics)
- [📄 Output Generated](#-output-generated)
- [🎯 Key Learning Outcomes](#-key-learning-outcomes)
- [🚀 Future Enhancements](#-future-enhancements)
- [💼 Resume Description](#-resume-description)
- [👩‍💻 Author](#-author)
- [📜 License](#-license)

---

## 📌 Project Overview

Traditional search engines return numerous links, requiring users to manually read and summarize information.

This project automates the entire research workflow using multiple AI agents.

The system searches the web in real time, scrapes content from multiple websites, combines the collected information, generates a structured research report, reviews the report using a Critic Agent, and allows users to export the report in Markdown and PDF formats.

The project demonstrates how multiple AI agents can collaborate to perform complex research tasks efficiently.

---

## 🚀 Features

- 🔍 Real-time Web Search using Tavily API
- 🌐 Multi-source Website Scraping
- 📄 Automatic URL Extraction
- 🧠 AI-powered Research Summarization
- ✍️ Professional Research Report Generation
- 🧐 AI Critic Agent for Report Evaluation
- 📑 Markdown Report Export
- 📕 PDF Report Export
- 💻 Interactive Streamlit Web Interface
- ⚡ Fast Multi-Agent Research Pipeline
- 🤖 Google Gemini 2.5 Flash Integration
---

# 🏗️ System Architecture

```text
                    User
                      │
                      ▼
             Streamlit Web Interface
                      │
                      ▼
             Multi-Agent Pipeline
                      │
        ┌─────────────┼─────────────┐
        ▼             ▼             ▼
  Tavily Search   URL Extractor   Web Scraper
        │                             │
        └─────────────┬───────────────┘
                      ▼
             Combined Research
                      ▼
             Summarizer Agent
                      ▼
               Writer Agent
                      ▼
               Critic Agent
                      ▼
        Markdown Report + PDF Report
```
---

# 📂 Project Structure

```text
multi-agent-research-system/

│── app.py
│── pipeline.py
│── agents.py
│── tools.py
│── utils.py
│── prompts.py
│── config.py
│── pdf_generator.py
│── requirements.txt
│── README.md
│── .env.example
│── .gitignore

├── reports/
│
└── screenshots/
```
---

# 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Streamlit | Web Application |
| LangChain | AI Agent Orchestration |
| Google Gemini 2.5 Flash | Large Language Model |
| Tavily Search API | Live Web Search |
| BeautifulSoup | Website Scraping |
| Requests | HTTP Requests |
| ReportLab | PDF Generation |
| Markdown | Report Export |
| Rich | Terminal UI |
---

# ⚙️ Installation Guide

## Clone Repository

```bash
git clone https://github.com/NavyaShreeIyarG/multi-agent-research-system.git
```

## Open Project

```bash
cd multi-agent-research-system
```

## Create Virtual Environment

```bash
python -m venv .venv
```

## Activate Virtual Environment

Windows

```bash
.venv\Scripts\activate
```

Linux / Mac

```bash
source .venv/bin/activate
```

## Install Requirements

```bash
pip install -r requirements.txt
```

## Configure Environment Variables

Create a `.env` file and add:

```env
GOOGLE_API_KEY=YOUR_API_KEY
TAVILY_API_KEY=YOUR_API_KEY
```

## Run Application

```bash
streamlit run app.py
```
---

# 🔄 Application Workflow

The system follows a sequential multi-agent pipeline to generate a research report.

```text
User Input
     │
     ▼
Search Web (Tavily)
     │
     ▼
Extract URLs
     │
     ▼
Scrape Websites
     │
     ▼
Combine Research
     │
     ▼
AI Summarization
     │
     ▼
Report Generation
     │
     ▼
AI Critic Review
     │
     ▼
Markdown & PDF Export
```

---

# 📸 Screenshots

## Home Page

> ![](screenshots/home.png)

```
screenshots/home.png
```

---

## Generated Research Report

> ![](screenshots/report.png)

```
screenshots/report.png
```

---

## Critic Review

> ![](screenshots/critic.png)

```
screenshots/critic.png
```

---

## PDF Export

> ![](screenshots/pdf.png)
  ![](screenshots/pdf1.png)

  

```
screenshots/pdf.png
```

---

# 📊 Example Research Topics

You can try topics like:

- Artificial Intelligence in Healthcare
- Future of Quantum Computing
- Blockchain Technology
- Climate Change
- Renewable Energy
- Electric Vehicles
- Cybersecurity Trends
- Internet of Things (IoT)
- Cloud Computing
- Generative AI
- Machine Learning in Finance
- Robotics in Manufacturing
- Edge Computing
- Space Exploration
- Digital Twins

---

# 📄 Output Generated

The system generates:

✅ Professional Research Report

✅ AI Critic Review

✅ Markdown (.md)

✅ PDF Report

---

# 🎯 Key Learning Outcomes

This project demonstrates practical knowledge of:

- Multi-Agent AI Systems
- Prompt Engineering
- LangChain Pipelines
- Google Gemini API
- Web Scraping using BeautifulSoup
- Tavily Search API
- Streamlit Application Development
- Markdown & PDF Report Generation
- Environment Variable Management
- Python Project Structure

---

# 🚀 Future Enhancements

- Conversation Memory
- Chat History
- Citation Generation
- Research Source Ranking
- Multi-language Support
- Voice Input
- Voice Output
- Docker Support
- Cloud Deployment (AWS/Azure)
- User Authentication
- Research History Database
- RAG (Retrieval-Augmented Generation)
- ChromaDB Integration
- FAISS Vector Search
- LangGraph Workflow

---

# 💼 Resume Description

### AI Multi-Agent Research Assistant

Developed an AI-powered Multi-Agent Research System using Python, LangChain, Google Gemini, Tavily Search API, BeautifulSoup, and Streamlit.

Implemented live web search, multi-source content extraction, AI summarization, report generation, AI critic evaluation, and Markdown/PDF export through an interactive web interface.

---

# 👩‍💻 Author

**Navya Shree Iyar G**

Master of Computer Applications (MCA)

Interested in Artificial Intelligence, Machine Learning,
Generative AI, Python Development, and Multi-Agent Systems.

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

It motivates future improvements and helps others discover the project.

---

# 📜 License

This project is intended for educational and portfolio purposes.