# AI Grammar Checker and Text Summarizer
# Application of LangGraph

## Overview

This project is an AI-powered Grammar Checker and Text Summarizer built using LangGraph, LangChain, and Groq LLM.

The application performs three tasks:

1. Detects grammar and spelling mistakes in the given text.
2. Corrects the text while preserving its original meaning.
3. Generates a short one-line summary of the corrected text.

The workflow is implemented using LangGraph nodes connected in a sequential pipeline.

---

## Technologies Used

* Python
* LangGraph
* LangChain
* Groq API
* Llama 3.1 8B Instant
* Python Dotenv

---

## Project Structure

```text
project/
│
├── main.py
├── nodes.py
├── .env
├── venv/
└── __pycache__/
```

---

## Workflow

Input Text
↓
Check Grammar Errors
↓
Correct Text
↓
Generate Summary
↓
Display Results

---

## Features

* Grammar mistake detection
* Spelling correction
* AI-powered text improvement
* One-line text summarization
* Graph-based workflow using LangGraph
* Interactive command-line interface

---

## Installation


### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

pip install langgraph 
pip install langchain-groq 
pip install python-dotenv


### Configure Environment Variables

Create a `.env` file and add:

```env
GROQ_API_KEY=your_api_key_here
```

---

## Run the Project

```bash
python main.py
```

---

## Example

Input:

```text
I has a book and she go to school everyday.
```

Output:

```text
GRAMMAR ERRORS
Incorrect verb usage and spelling mistakes found.

CORRECTED TEXT
I have a book and she goes to school every day.

SUMMARY
A person describes having a book and attending school.
```

---
## Author

Sakshi Patil
