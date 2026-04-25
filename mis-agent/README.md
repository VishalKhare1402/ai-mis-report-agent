# AI MIS Report Agent

This project is an AI-powered system that automatically generates MIS (Management Information System) reports.

It simulates operational data, processes it, and uses an LLM to generate structured business reports.

---

## 🚀 Features

- Automated MIS report generation
- Uses SQLite for storing operational data
- AI-generated insights using Groq API
- Structured reports with:
  - Summary
  - Key Metrics
  - Issues
  - Recommendations

---

## 🛠 Tech Stack

- Python
- SQLite
- Groq API (LLM)
- Prompt Engineering

---

## ▶️ How to Run

1. Install dependencies:
pip install groq

2. Set your API key:
setx GROQ_API_KEY "your_api_key"

3. Run:
python setup_database.py
python main.py

---

## 📌 Use Case

This project automates manual reporting work typically done in operations teams, saving time and providing consistent insights.

---

## 📂 Project Structure

mis-agent/
│── main.py
│── agent.py
│── setup_database.py
│── database/
│── outputs/
│── README.md

---

## 👨‍💻 Author

Vishal Khare