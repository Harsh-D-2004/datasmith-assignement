import json
import re


def extract_and_parse_llm_json(chat_completion):
    raw = chat_completion.choices[0].message.content
    cleaned = re.sub(r"^```(?:json)?|```$", "", raw.strip(), flags=re.MULTILINE)
    return json.loads(cleaned)


def decide_next_step(context: str, prompt: str, client) -> dict:
    print("[llm] Running decision gate")

    with open("prompts/decision_prompt.txt", "r", encoding="utf-8") as f:
        template = f.read()

    decision_prompt = (
        template.replace("<<CONTEXT>>", context)
        .replace("<<USER_PROMPT>>", prompt)
    )

    response = client.chat.send(
        model="meta-llama/llama-3.1-405b-instruct:free",
        messages=[{"role": "user", "content": decision_prompt}]
    )

    return extract_and_parse_llm_json(response)


def run_final_analysis(context: str, prompt: str, client) -> dict:
    print("[llm] Running final analysis")

    with open("prompts/analysis_prompt.txt", "r", encoding="utf-8") as f:
        template = f.read()

    final_prompt = (
        template.replace("<<CONTEXT>>", context)
        .replace("<<USER_PROMPT>>", prompt)
    )

    response = client.chat.send(
        model="meta-llama/llama-3.1-405b-instruct:free",
        messages=[{"role": "user", "content": final_prompt}]
    )

    return extract_and_parse_llm_json(response)
