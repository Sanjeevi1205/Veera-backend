from fastapi import APIRouter
from fastapi.responses import StreamingResponse
import os
from openai import OpenAI
from dotenv import load_dotenv
from fastapi import APIRouter, Depends   # ✅ ADD Depends
from app.utils.deps import get_current_user


# ✅ Load environment variables
load_dotenv()

router = APIRouter(prefix="/ai", tags=["AI"])

# ✅ Get API key safely
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("❌ OPENAI_API_KEY not found. Please set it in .env file")

print("✅ Loaded API KEY:", api_key[:10], "...")  # safe partial print

client = OpenAI(api_key=api_key)


# ✅ ✅ NORMAL CHAT (DEBUG VERSION)
@router.post("/chat")
async def chat(data: dict):
    prompt = data.get("prompt")

    try:
        print("📩 Prompt received:", prompt)

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        print("✅ OpenAI Response received")

        return {
            "response": response.choices[0].message.content
        }

    except Exception as e:
        print("❌ ERROR FROM OPENAI:", str(e))
        return {
            "response": f"Error: {str(e)}"
        }


# ✅ ✅ STREAMING CHAT (SAFE VERSION)
@router.post("/chat")
async def chat(data: dict, user=Depends(get_current_user)):   # ✅ ADD USER
    prompt = data.get("prompt")

    try:
        print("📩 Prompt received:", prompt)
        print("👤 Logged user:", user["sub"])  # ✅ email from token

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        return {
            "response": response.choices[0].message.content,
            "user": user["sub"]   # optional
        }

    except Exception as e:
        print("❌ ERROR FROM OPENAI:", str(e))
        return {
            "response": f"Error: {str(e)}"
        }
