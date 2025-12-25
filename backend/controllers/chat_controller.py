import uuid
from fastapi.responses import JSONResponse
from openrouter import OpenRouter

from service.extraction import extract_files_to_text
from service.llm import decide_next_step, run_final_analysis

IN_PROGRESS_CACHE = {}

def handle_chat(
        files,
        prompt,
        request_id,
        source,
        api_key
):
    print("[controller] Incoming chat request")

    # Step 1: Restore or extract context
    if request_id and request_id in IN_PROGRESS_CACHE:
        print(f"[controller] Using cached request_id: {request_id}")
        combined_text = IN_PROGRESS_CACHE[request_id]["extracted_text"]
    else:
        combined_text = extract_files_to_text(files) if files else ""
        request_id = str(uuid.uuid4())
        print(f"[controller] New request_id generated: {request_id}")

    # Step 2: Decision gate
    with OpenRouter(api_key=api_key) as client:
        decision = decide_next_step(combined_text, prompt, client)

    if decision["action"] == "FOLLOW_UP":
        print("[controller] Follow-up required")
        IN_PROGRESS_CACHE[request_id] = {
            "extracted_text": combined_text,
            "source": source
        }

        return JSONResponse({
            "type": "follow_up",
            "request_id": request_id,
            "question": decision["question"]
        }, status_code=200)

    # Step 3: Final analysis
    with OpenRouter(api_key=api_key) as client:
        result = run_final_analysis(combined_text, prompt, client)

    if request_id in IN_PROGRESS_CACHE:
        print(f"[controller] Clearing cache for request_id: {request_id}")
        del IN_PROGRESS_CACHE[request_id]

    return JSONResponse(result, status_code=200)
