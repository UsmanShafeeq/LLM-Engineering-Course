from fastapi import FastAPI
from pydantic import BaseModel
import requests

# 🚀 Create FastAPI app
app = FastAPI()

print("🚀 LLM Backend Running...")

# =========================
# 📦 REQUEST MODEL
# =========================

class ChatRequest(BaseModel):
    message: str

# =========================
# 🏠 HOME ROUTE
# =========================

@app.get("/")
def home():
    return {"message": "LLM Backend is running"}

# =========================
# 🤖 CHAT ROUTE
# =========================

@app.post("/chat")
def chat(req: ChatRequest):

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi3",
            "prompt": req.message,
            "stream": False
        }
    )

    data = response.json()

    return {
        "input": req.message,
        "response": data["response"]
    }