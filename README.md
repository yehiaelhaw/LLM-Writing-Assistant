# 📝 LLM Writing Assistant

This is a local writing assistant that combines **Streamlit** for the frontend, **FastAPI** for the backend, and **Ollama (LLaMA3)** as the local large language model. It helps you rewrite or correct texts in various tones such as *friendly*, *professional*, *formal*, and more — entirely offline and private.

---

## ✨ Features

- Grammar correction or full text enhancement
- Tone selection: *friendly*, *formal*, *professional*, *social*, *emojify*
- Inline diff viewer to highlight changes
- 100% local: no external API calls or cloud processing

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit  
- **Backend:** FastAPI  
- **Local LLM:** Ollama (`llama3:8b`)

---

## 🚀 Getting Started

### 1. Install Ollama

You need [Ollama](https://ollama.com/) installed and running locally.

```bash
ollama pull llama3:8b
ollama serve
```

> ⚠️ Ollama listens on default port 11434. Make sure no other process is using that port.

---

### 2. Set Up Virtual Environment and Dependencies

#### Create a Virtual Environment

```bash
python -m venv .pyenv
```

#### Activate the Environment

- On **Windows**:
  ```bash
  .pyenv\Scripts\activate
  ```

- On **Unix or macOS**:
  ```bash
  source .pyenv/bin/activate
  ```

#### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Run the Application

#### Start the Backend

```bash
uvicorn backend:app --reload
```

This will start the FastAPI backend at:  
http://127.0.0.1:8000

#### Start the Frontend

In a separate terminal:

```bash
streamlit run frontend.py
```

This will launch the frontend UI in your browser.

---

## 📂 Project Structure

```
.
├── backend.py        # FastAPI backend with LLM logic
├── frontend.py       # Streamlit user interface
├── LLM Demo.mp4      # Demo video showcasing how to use the LLM-based application
├── requirements.txt  # Python dependencies
└── README.md         # Documentation
```

---

## 🧠 Example Use Cases

- Improve grammar and style of a seminar paper
- Rewrite casual text in a professional tone
- Make posts more engaging with emojis or hashtags
