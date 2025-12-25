from typing import Optional, List
from fastapi import APIRouter, UploadFile, File, Form
from controllers.chat_controller import handle_chat
from dotenv import load_dotenv
import os

router = APIRouter()
load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPEN_ROUTER_API_KEY")


@router.post("/chat")
async def chat(
        files: Optional[List[UploadFile]] = File(None),
        prompt: str = Form(""),
        request_id: Optional[str] = Form(None),
        source: Optional[str] = Form("")
):
    try:
        return handle_chat(
            files=files,
            prompt=prompt,
            request_id=request_id,
            source=source,
            api_key=OPENROUTER_API_KEY
        )
    except Exception as e:
        print("[error]", str(e))
        return {"error": "Internal server error"}
