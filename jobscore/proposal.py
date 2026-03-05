from groq import Groq
from config import load_api_key, MODEL, MAX_TOKENS, PROMPTS_DIR


def _load_prompt() -> str:
    return (PROMPTS_DIR / "proposal_prompt.txt").read_text(encoding="utf-8")


def _build_user_message(job_posting: str, score: dict) -> str:
    verdict = score.get("verdict", "")
    overall = score.get("overall_score", "")
    green_flags = ", ".join(score.get("green_flags", []))
    red_flags = ", ".join(score.get("red_flags", []))

    skill_match_reason = (
        score.get("breakdown", {})
             .get("skill_match", {})
             .get("reason", "")
    )

    return f"""Write Ali's proposal using the Hook → Proof → Fit → CTA structure.

JOB POSTING:
{job_posting}

CONTEXT (do NOT mention these numbers in the proposal):
- Skill alignment: {skill_match_reason}
- Client signals: {green_flags}
- Watch-outs: {red_flags}

STRICT OUTPUT FORMAT — write exactly 4 short paragraphs, one per section:

Paragraph 1 — HOOK: One or two sentences. Pick one specific technical detail or pain point from the job post and address it directly. Do NOT introduce yourself. Do NOT say what you can do.

Paragraph 2 — PROOF: Name 1-2 of Ali's real projects that are most relevant. State what they do concretely. No adjectives — just what was built and deployed.

Paragraph 3 - FIT: One or two sentences mirroring their specific stack or domain back at them. Show you are ready to start, not that you are learning.

Paragraph 4 — CTA: One sentence. Low-friction ask. Not "I look forward to hearing from you."

Use only plain ASCII characters. No em dashes, no special symbols.

BANNED - do not write any of these: "complex task", "deep understanding", "high-quality solution", "I am confident", "perfect fit", "demonstrates the ability", "demands", "critical component", "essential to focus", any restatement of what the client already said in their post.
"""


def generate_proposal(job_posting: str, score: dict) -> str:
    """
    Generate a tailored proposal for the given job posting.
    Returns proposal as plain text string.
    """
    client = Groq(api_key=load_api_key())
    system_prompt = _load_prompt()
    user_message = _build_user_message(job_posting, score)

    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        temperature=0.4,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ],
    )

    return response.choices[0].message.content.strip()
