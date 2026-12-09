
# 🦙 OllaPy

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Ollama](https://img.shields.io/badge/Powered%20by-Ollama-black)
![Version](https://img.shields.io/badge/version-0.1.0-7C5CFC)

A modern, lightweight local AI chat interface
powered by Ollama and built with Streamlit.

## Preview

![OllaPy interface](<img width="1847" height="895" alt="screenshot" src="https://github.com/user-attachments/assets/e2058db0-9da0-48b5-9759-9a5c0f2c2f42" />)

## Features

- Local AI inference with Ollama
- Multiple conversations
- AI model selection
- Real-time response streaming
- Image attachments with compatible vision models
- PDF and TXT file support
- Modern dark interface
- Custom CSS styling
- No external API key required

## Requirements

- Python
- Ollama
- At least one installed AI model

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/OllaPy.git
cd OllaPy
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install an AI model:

```bash
ollama pull llama3.2
```

Make sure Ollama is running.

## Usage

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Project structure

- app.py — application logic
- style.css — interface styling
- .streamlit/config.toml — theme configuration
- assets/ — screenshots and graphics

## Roadmap

- [x] Local AI chat
- [x] Multiple conversations
- [x] File attachments
- [x] Streaming responses
- [x] Custom interface
- [ ] Persistent chat history
- [ ] Rename and delete conversations
- [ ] Conversation search
- [ ] Model settings
- [ ] Export conversations
