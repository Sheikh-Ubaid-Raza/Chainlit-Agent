
---

# 📦 Chainlit Agent Setup Guide

This guide will help you set up and run a Chainlit UI integrated with an OpenAI Agent (compatible with Gemini) using `uv`.

---

## 📁 Step 1: Create Project Folder

```bash
mkdir chainlit-agent
cd chainlit-agent
```

---

## 🛠️ Step 2: Initialize the UV Environment

```bash
uv init
uv venv
```

Then activate the virtual environment:

* On **Windows**:

  ```bash
  .venv\Scripts\activate
  ```

---

## 📦 Step 3: Install Required Packages

```bash
uv add chainlit
uv add openai-agents
```

---

## 💻 Step 4: Open the Project in VS Code

```bash
code .
```

---

## 🚀 Step 5: Run Chainlit

To test a basic Chainlit file:

```bash
uv run chainlit hello
```

To run your custom Chainlit + Agent integration (e.g., `chatbot.py` ):

```bash
uv run chainlit run chatbot.py
```

> 📌 Make sure `chatbot.py` is in your project root and contains valid Chainlit + agent code.

---

## ✅ .env File (Optional)

If you're using environment variables (e.g., for Gemini API key), create a `.env` file:

```
GEMINI_API_KEY=your_api_key_here
```

---

