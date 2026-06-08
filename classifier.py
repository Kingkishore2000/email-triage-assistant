import json
import ollama


def classify_email(email_text):

    prompt = f"""
You are an email classifier.

Classify the email into:

Urgency:
- High
- Medium
- Low

Category:
- Inquiry
- Complaint
- Action Required
- Informational

Return ONLY valid JSON.

Example:

{{
 "urgency":"High",
 "category":"Complaint"
}}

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

    content = response["message"]["content"]

    try:
        return json.loads(content)
    except:
        return {
            "urgency": "Medium",
            "category": "Inquiry"
        }