# 🗺️ AI Learning Roadmap Generator

A beautiful Streamlit app that uses OpenAI or Gemini to generate structured **30-day learning roadmaps** for any skill — complete with daily topics, practice tasks, resources, and a final project.

---

## ✨ Features

| Feature | Details |
|---|---|
| 🤖 AI-Powered | OpenAI GPT-4o or Google Gemini 1.5 Pro |
| 📅 30-Day Structure | 4 weeks × daily breakdown |
| 🎯 Personalised | Beginner / Intermediate / Advanced levels |
| 🔴 Live Streaming | Watch the roadmap generate in real time |
| 📄 PDF Export | Styled, downloadable PDF |
| 📝 TXT Export | Plain text file |
| 📋 Copy to Clipboard | One-click copy |
| 🔗 LangChain Optional | Toggle LangChain orchestration on/off |
| 🌙 Dark UI | Editorial dark theme |

---

## 📁 Project Structure

```
ai_roadmap_generator/
│
├── app.py                    ← Main Streamlit app
├── requirements.txt          ← Python dependencies
├── .env.example              ← Environment variables template
│
├── utils/
│   ├── __init__.py
│   ├── prompts.py            ← Prompt templates & builder
│   └── ai_generator.py       ← OpenAI / Gemini / LangChain logic
│
└── exports/
    ├── __init__.py
    └── exporter.py           ← PDF, TXT export functions
```

---

## 🚀 Quick Start

### Step 1 — Clone / Download the project

```bash
git clone https://github.com/yourname/ai-roadmap-generator
cd ai-roadmap-generator
```

Or just download and extract the zip.

### Step 2 — Create a virtual environment (recommended)

```bash
# Create
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac / Linux)
source venv/bin/activate
```

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Configure your API key

```bash
# Copy the template
cp .env.example .env

# Open .env in any text editor and add your key
```

Your `.env` file should look like this:

```env
# For OpenAI (default)
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxx
AI_PROVIDER=openai

# OR for Gemini
GEMINI_API_KEY=AIzaxxxxxxxxxxxxxxxxxxxx
AI_PROVIDER=gemini
```

**Getting API keys:**
- OpenAI → https://platform.openai.com/api-keys
- Gemini → https://aistudio.google.com/app/apikey

### Step 5 — Run the app

```bash
streamlit run app.py
```

Your browser will open automatically at **http://localhost:8501** 🎉

---

## 🎮 How to Use

1. **Enter a skill** in the input field (e.g. "Python", "Data Science", "AI Automation")
2. **Select your experience level** from the sidebar
3. **Click "Generate Roadmap"**
4. Watch it stream in real time
5. **Export** as PDF, TXT, or copy to clipboard

---

## ⚙️ Configuration Options

| Option | Where | Default | Description |
|---|---|---|---|
| `AI_PROVIDER` | `.env` | `openai` | Set to `openai` or `gemini` |
| `OPENAI_MODEL` | `.env` | `gpt-4o` | Change to `gpt-4-turbo`, `gpt-3.5-turbo`, etc. |
| `GEMINI_MODEL` | `.env` | `gemini-1.5-pro` | Change to `gemini-1.5-flash` for speed |
| Experience Level | Sidebar | `Beginner` | Adjusts prompt difficulty |
| LangChain | Sidebar toggle | `Off` | Route through LangChain orchestration |

---

## 📦 Dependencies Explained

```
streamlit          → The web UI framework
openai             → Official OpenAI Python SDK
google-generativeai → Google Gemini SDK
langchain          → LLM orchestration (optional)
langchain-openai   → LangChain + OpenAI connector
langchain-google-genai → LangChain + Gemini connector
fpdf2              → PDF generation
python-dotenv      → Loads .env variables
```

---

## 💡 Suggestions to Improve the App

### Near-term (Easy)
- [ ] Add a **progress tracker** — users mark days as complete
- [ ] Store roadmaps in **SQLite** so they persist across sessions
- [ ] Add **Markdown download** option
- [ ] Let users **edit the roadmap** inline before exporting

### Medium-term
- [ ] **User accounts** with Streamlit-Authenticator
- [ ] **Roadmap history** — browse and reload past roadmaps
- [ ] Add a **quiz generator** per week using the AI
- [ ] Support **multiple languages** (pass locale to prompt)
- [ ] Add a **"Adjust Roadmap"** feature — re-generate with custom constraints

### Advanced
- [ ] **Vector DB (Chroma / Pinecone)** — store roadmaps and do semantic search
- [ ] **RAG** — inject curated course/resource data before generation
- [ ] **Agentic mode** with LangGraph — AI searches the web for latest resources
- [ ] Deploy on **Streamlit Cloud / Railway / Render** with one-click
- [ ] Add **Slack / Email** export — send the roadmap directly

---

## 🛠️ Troubleshooting

| Problem | Fix |
|---|---|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `API key error` | Check your `.env` file — make sure the key is correct |
| PDF export fails | Run `pip install fpdf2` |
| LangChain toggle fails | Install `pip install langchain langchain-openai` |
| Blank page in browser | Hard refresh with Ctrl+Shift+R |

---

## 📄 License

MIT — free to use, modify, and distribute.
