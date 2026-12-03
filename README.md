<div align="center">

# 🧠 RAGBot

### Agentic Knowledge Assistant

Ask questions about **Feature Engineering & EDA**, run **calculations**, and chat with **memory**, all through an AI agent that picks its own tools.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-🦜🔗-1C3C3C)
![Groq](https://img.shields.io/badge/Groq-GPT--OSS--20B-F55036)
![FAISS](https://img.shields.io/badge/FAISS-Vector%20DB-0467DF)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?logo=streamlit&logoColor=white)

🌐 **Live App:** `https://<your-app>.streamlit.app`

</div>

---

## ✨ Features

|     | Feature                   | What it does                                                                                 |
| --- | ------------------------- | -------------------------------------------------------------------------------------------- |
| 🔎  | **Semantic Search**       | Finds the most relevant PDF chunks using FAISS + MiniLM embeddings                           |
| 📚  | **Source Citations**      | Shows the page number and text of every retrieved chunk                                      |
| 🧠  | **Conversational Memory** | Follow-ups like _"Why is it important?"_ are understood via `st.session_state`               |
| 🧮  | **Calculator Tool**       | Safe math evaluation (no `eval`), also available in the sidebar                              |
| 🤖  | **Agent Loop**            | The model decides which tool to call, the app executes it, the model writes the final answer |
| 🛡️  | **No Hallucination**      | Answers only from the document; says so when it cannot find something                        |
| ⚡  | **Fast Inference**        | GPT-OSS 20B served by Groq                                                                   |

---

## 🛠️ Agent Tools

| Tool               | Icon | Used for                               | Example                        |
| ------------------ | ---- | -------------------------------------- | ------------------------------ |
| `calculator`       | 🧮   | Any math or arithmetic                 | `What is 125 * 48?`            |
| `knowledge_search` | 🔎   | Questions about the PDF knowledge base | `What is feature engineering?` |

> 💬 Greetings and "what can you do?" questions are answered directly with **no tool**.

---

## 🏗️ How It Works

```text
            ┌──────────────┐
            │  User (UI)   │  Streamlit chat
            └──────┬───────┘
                   ▼
            ┌──────────────┐
            │    Agent     │  GPT-OSS 20B + history
            └──────┬───────┘
         needs a tool?
        ┌──────────┴───────────┐
        ▼                      ▼
 ┌─────────────┐      ┌────────────────────┐
 │ 🧮 calculator│      │ 🔎 knowledge_search │
 └──────┬──────┘      └─────────┬──────────┘
        │                       ▼
        │              FAISS ➜ top-k chunks
        └───────────┬───────────┘
                    ▼
            ToolMessage (result)
                    ▼
            ┌──────────────┐
            │ Final answer │  + sources + tool pills
            └──────────────┘
```

**RAG pipeline:**
`PDF 📄 ➜ Chunking ✂️ ➜ Embeddings 🔢 ➜ FAISS 🗄️ ➜ Retrieval 🔎 ➜ Context ➜ GPT-OSS 🤖 ➜ Answer`

---

## 🧰 Tech Stack

| Layer          | Tool                                        |
| -------------- | ------------------------------------------- |
| 🦜 Framework   | LangChain (core, community, text splitters) |
| 🤖 LLM         | `openai/gpt-oss-20b` via Groq               |
| 🔢 Embeddings  | `sentence-transformers/all-MiniLM-L6-v2`    |
| 🗄️ Vector DB   | FAISS (saved locally in `faiss_index/`)     |
| 📄 PDF Loading | LangChain PDF loader                        |
| 🎨 UI          | Streamlit                                   |
| 🔐 Config      | python-dotenv                               |

---

## 📁 Project Structure

```text
ragbot/
│
├── app.py                  # 🎨 Streamlit UI
├── agent.py                # 🤖 Agent loop + tool execution
├── tools.py                # 🛠️ calculator + knowledge_search
├── rag.py                  # 🔎 Retrieval + RAG logic
├── create_vectorstore.py   # 🗄️ Builds FAISS index
│
├── test_groq.py            # ✅ Groq connection
├── test_pdf.py             # ✅ PDF loading
├── test_chunking.py        # ✅ Chunking
├── test_retrieval.py       # ✅ Retriever
├── test_rag.py             # ✅ RAG pipeline
├── test_tools.py           # ✅ Calculator
├── test_agent.py           # ✅ Agent + tools
│
├── requirements.txt
├── runtime.txt
├── .gitignore
├── .env                    # 🔒 local only, never committed
├── README.md
│
├── .streamlit/
│   └── config.toml         # 🎛️ Streamlit theme / settings
│
├── data/
│   └── feature_engineering.pdf
│
└── faiss_index/
    ├── index.faiss
    └── index.pkl
```

---

## 🚀 Installation

**1️⃣ Clone**

```bash
git clone https://github.com/<your-username>/ragbot.git
cd ragbot
```

**2️⃣ Create virtual environment**

```bash
python -m venv venv

# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

**3️⃣ Install dependencies**

```bash
pip install -r requirements.txt
```

---

## 🔑 Configuration

Get a free API key from [Groq Console](https://console.groq.com), then create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

> ⚠️ Never commit `.env`. It is listed in `.gitignore`.

---

## ▶️ Usage

**1️⃣ Build the vector database** (only once, the `faiss_index/` folder is already included)

```bash
python create_vectorstore.py
```

**2️⃣ Run the app**

```bash
streamlit run app.py
```

**3️⃣ Open** `http://localhost:8501` 🎉

---

## 🧪 Testing

Each component can be tested on its own:

```bash
python test_groq.py        # 🔌 API works?
python test_pdf.py         # 📄 PDF readable?
python test_chunking.py    # ✂️ Chunks OK?
python test_retrieval.py   # 🔎 Right chunks returned?
python test_rag.py         # 🤖 Basic RAG works?
python test_tools.py       # 🧮 Calculator safe + correct?
python test_agent.py       # 🧠 Agent picks and runs tools?
```

### 💡 Try These Questions

| Type            | Question                       | Expected                |
| --------------- | ------------------------------ | ----------------------- |
| 🔎 Knowledge    | What is feature engineering?   | `knowledge_search`      |
| 🧠 Follow-up    | Why is it important?           | Uses chat memory        |
| 🧮 Math         | What is 125 \* 48?             | `calculator` → **6000** |
| 💬 General      | What can you help me with?     | Direct answer           |
| 🚫 Out of scope | What is the capital of France? | Politely declines       |

---

## ☁️ Deployment (Streamlit Community Cloud)

1. 📤 Push the repo to GitHub (with `faiss_index/` included, `.env` excluded)
2. 🌐 Go to [share.streamlit.io](https://share.streamlit.io) ➜ **New app**
3. 📂 Select repo, branch `main`, main file `app.py`
4. ⚙️ In **Advanced settings**, pick Python **3.11**
5. 🔐 Add the secret under **Secrets**:
   ```toml
   GROQ_API_KEY = "your_groq_api_key_here"
   ```
6. 🚀 Click **Deploy**

---

## ⚙️ Key Settings

| Setting                         | Value                     | File                     |
| ------------------------------- | ------------------------- | ------------------------ |
| Chunks retrieved (`K`)          | 4                         | `rag.py`                 |
| Score cutoff (`MAX_SCORE`)      | 1.2 (L2, lower is better) | `rag.py`                 |
| Memory window                   | last 6 messages           | `rag.py`, `agent.py`     |
| Max agent steps                 | 5                         | `agent.py`               |
| Streamlit theme / server config | see file                  | `.streamlit/config.toml` |

---

## 🔒 Safety Notes

- 🧮 Calculator uses Python's `ast` with a whitelist of operators, **never `eval()`**
- 🔐 API key is loaded from `.env` or Streamlit Secrets only
- 🛡️ Agent is told to answer only from retrieved context

---

## 👤 Author

**Abdullah**, Financial Technology, FAST NUCES Islamabad

Built as part of the **atomcamp** Agentic AI course 🎓

---

<div align="center">⭐ Star this repo if it helped you!</div>
