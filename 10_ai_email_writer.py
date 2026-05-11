import requests
import json

print("\n📧 AI Email Automation System (PRO)\n")

# 🧠 Email type
email_type = input("Email type (job / business / complaint / resume / cover): ")

# 🧠 Topic input
topic = input("Enter topic: ")

# 🧠 Structured prompt (industry style)
prompt = f"""
You are a professional AI email generator.

Generate a high-quality {email_type} email.

Topic:
{topic}

Return ONLY in JSON format:

{{
  "subject": "",
  "email_body": ""
}}

Rules:
- Professional tone
- No explanation
- Proper formatting
"""

# 🌐 Call local LLM
response = requests.post(
    "http://localhost:11434/api/generate",
    json={"model": "phi3", "prompt": prompt, "stream": False},
)

data = response.json()

# 🧠 Extract response
output = data["response"]

print("\n📧 RAW OUTPUT:\n")
print(output)

# 🧠 Try parsing JSON safely
try:
    email_data = json.loads(output)

    print("\n━━━━━━━━━━━━━━━━━━━━━━━")
    print("📌 SUBJECT:")
    print(email_data["subject"])

    print("\n📩 EMAIL BODY:")
    print(email_data["email_body"])

    print("━━━━━━━━━━━━━━━━━━━━━━━")

except Exception as e:
    print("\n⚠️ Could not parse JSON properly.")
    print("Fix prompt or model output formatting.")
