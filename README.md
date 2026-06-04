# 🔬 AI Research Paper Summarization Agent

> UET Taxila — AI Assignment 1 — 2025  
> Maham Zafar (22-SE-11) · Ahmad Saad (22-SE-14) · Ayesha Latif (22-SE-29)

---

## 🚀 Quick Setup

### Step 1 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 2 — Set your API key
Create a `.env` file in this folder (copy from `.env.example`):
```
GROQ_API_KEY=your_groq_api_key_here
```
Get your free key at: https://console.groq.com

### Step 3 — Run the app
```bash
python -m streamlit run app.py
```

Open your browser at: **http://localhost:8501**

---

## 📁 Project Structure

```
AI Research Assistant/
├── app.py              ← Streamlit UI
├── graph.py            ← LangGraph agent pipeline
├── .env                ← Your API keys (never share this!)
├── .env.example        ← Template for .env
├── requirements.txt    ← Python dependencies
└── README.md
```

---

## 🧠 How It Works

The system uses a **LangGraph pipeline** with 6 sequential agent nodes:

```
User Input
    ↓
[1] Summarize Node       → Generates abstract-style summary
    ↓
[2] Key Findings Node    → Extracts numbered findings/results
    ↓
[3] Methodology Node     → Describes tools, methods, datasets
    ↓
[4] Contributions Node   → Lists novel contributions
    ↓
[5] Simplify Node        → Layman-friendly explanation
    ↓
[6] Compile Node         → Merges all into final report
    ↓
Output (Tabs + Download)
```

---

## ⚙️ Tech Stack

| Component | Technology |
|---|---|
| UI | Streamlit |
| Agent Framework | LangGraph |
| LLM | Llama 3.3 70B (via Groq) |
| Language | Python 3.10+ |
| PDF Parsing | pypdf |
| Config | python-dotenv |

---

## 💡 Usage Tips

- Paste the **full paper text** for best results
- Upload **PDF** directly — text is auto-extracted
- Results take about **20–30 seconds** (6 LLM calls)
- Download the full report as a **Markdown file**
