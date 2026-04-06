def get_llm():
    import os
    os.environ.setdefault("OPENAI_API_KEY", "ollama")
    os.environ.setdefault("OPENAI_API_BASE", "http://localhost:11434/v1")
    return "ollama/llama3.2:1b"


# app/services/llm.py


