import ollama


def generate_reply(
    email_text,
    urgency,
    category
):

    prompt = f"""
You are a professional support assistant.

Email Category:
{category}

Urgency:
{urgency}

Write a professional reply.

Do not promise actions.
Do not mention AI.

Email:
{email_text}
"""

    response = ollama.chat(
        model="gemma:2b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]