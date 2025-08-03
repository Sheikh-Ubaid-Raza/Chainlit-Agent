
# 🤖 Chainlit Gemini Agent Chatbot

Hey there! 👋
This is a simple chatbot project built with **Chainlit UI** and the **OpenAI Agents SDK**, connected to **Gemini (Google's LLM)** using an OpenAI-compatible API. It’s perfect if you’re just getting started with agents or want to build a clean UI with memory and a Gemini-powered brain behind the scenes.

---

## 🧰 What This Project Does

* Shows a chatbot UI in your browser using Chainlit
* Uses Gemini (via OpenAI Agents SDK) as the LLM backend
* Remembers your conversation in one session
* Easy to run and customize
* Supports `.env` file for your Gemini API key

---

## ⚙️ Setup Guide

Here’s how to get everything running step-by-step.

### 🔹 1. Make a new folder

```bash
mkdir chainlit-agent
cd chainlit-agent
```

### 🔹 2. Set up your environment using `uv`

```bash
uv init
uv venv
```

Then activate the virtual environment:

* **On Windows**:

  ```bash
  .venv\Scripts\activate
  ```

### 🔹 3. Install required packages

```bash
uv add chainlit
uv add openai-agents
uv add python-dotenv
```

> `python-dotenv` lets us use a `.env` file for your API key.

---

## 🚀 Run the Chatbot

You can test if Chainlit is working with:

```bash
uv run chainlit hello
```

Then run your actual chatbot:

```bash
uv run chainlit run chatbot.py
```

Make sure your file is named `chatbot.py` and is in the root of your project folder.

---

## 🔐 Add Your Gemini API Key

Create a `.env` file like this:

```
GEMINI_API_KEY=your_api_key_here
```

You can get your key from [Google AI Studio](https://makersuite.google.com/).

---

## 💬 How It Works

When you send a message, it's stored in memory for that session. The agent (using your instructions) processes it with Gemini and sends back a reply. Here’s a quick look at that logic:

```python
memory.append({"role": "user", "content": message.content})
response = await Runner.run(agent, memory, run_config=config)
memory.append({"role": "assistant", "content": response.final_output})
```

---

## 📦 Folder Overview

```
chainlit-agent/
├── chatbot.py       # Main bot logic
├── .env             # Your Gemini API key
├── .venv/           # Virtual environment
└── README.md        # This file
```

---

## 🙌 Thanks To

* [Chainlit](https://github.com/Chainlit/chainlit)
* [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)
* [Google Gemini API](https://ai.google.dev/)

---

