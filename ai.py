
import requests

OLLAMA_URL = "http://localhost:11434"


def ollama_status(model="llama3.2:1b"):
    """Check whether Ollama is running and the model is available."""
    try:
        response = requests.get(
            f"{OLLAMA_URL}/api/tags",
            timeout=5
        )
        response.raise_for_status()

        models = response.json().get("models", [])
        available = [
            item.get("name", "")
            for item in models
        ]

        model_ready = any(
            name == model or name.startswith(model + ":")
            for name in available
        )

        return {
            "running": True,
            "model_ready": model_ready,
            "models": available
        }

    except requests.RequestException:
        return {
            "running": False,
            "model_ready": False,
            "models": []
        }


def ask_ollama(question, financial_context, model="llama3.2:1b"):
    """Ask Ollama a question using the user's financial data."""

    prompt = f"""
You are FinanceAI, a helpful personal finance assistant.

Use the financial information below to answer the user's question.
Do not invent transactions, income, expenses, or financial figures.
If information is missing, clearly say so.
Give simple, practical explanations.

USER FINANCIAL DATA:
{financial_context}

USER QUESTION:
{question}

Provide a clear and friendly answer.
"""

    try:
        response = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()
        return response.json().get(
            "response",
            "No response received from Ollama."
        )

    except requests.exceptions.ConnectionError:
        return "Ollama is not running. Start Ollama and try again."

    except requests.exceptions.Timeout:
        return "Ollama took too long to respond. Please try again."

    except requests.RequestException as error:
        return f"AI request failed: {error}"
