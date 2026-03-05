import json
from groq import Groq
from json_repair import repair_json
from config import load_api_key, MODEL, MAX_TOKENS, PROMPTS_DIR


def _load_prompt() -> str:
    return (PROMPTS_DIR / "score_prompt.txt").read_text(encoding="utf-8")


def _parse_json(raw: str) -> dict:
    """Strip markdown fences, repair common LLM JSON errors, and parse."""
    cleaned = raw.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.split("```")[1]
        if cleaned.startswith("json"):
            cleaned = cleaned[4:]
    repaired = repair_json(cleaned.strip())
    return json.loads(repaired)


def score_job(job_posting: str) -> dict:
    """
    Send job posting to Groq, return parsed score object.
    Retries once if JSON parsing fails.
    """
    client = Groq(api_key=load_api_key())
    system_prompt = _load_prompt()

    def _call() -> str:
        response = client.chat.completions.create(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            temperature=0.2,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Score this Upwork job posting:\n\n{job_posting}"},
            ],
        )
        return response.choices[0].message.content

    # First attempt
    raw = _call()
    try:
        return _parse_json(raw)
    except (json.JSONDecodeError, ValueError):
        pass

    # Retry once with a stricter nudge
    print("[scorer] JSON parse failed, retrying...")
    retry_response = client.chat.completions.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        temperature=0.0,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Score this Upwork job posting:\n\n{job_posting}"},
            {"role": "assistant", "content": raw},
            {"role": "user", "content": "Return ONLY the raw JSON object. No markdown, no explanation."},
        ],
    )
    raw2 = retry_response.choices[0].message.content
    try:
        return _parse_json(raw2)
    except (json.JSONDecodeError, ValueError):
        print("[scorer] Failed to parse JSON after retry. Raw response:\n")
        print(raw2)
        raise SystemExit(1)