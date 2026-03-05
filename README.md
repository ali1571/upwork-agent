# upwork-agent

A CLI tool that scores Upwork job postings and generates tailored proposals.

Paste a job posting, get a win probability score (1-10) with a breakdown, and a ready-to-send proposal — all in the terminal.

## What it does

- Scores a job on 5 factors: budget quality, client seriousness, competition level, scope clarity, and skill match
- Flags red and green signals from the posting
- Generates a short, specific proposal in your voice

## Stack

- Python 3.11+
- [Groq API](https://console.groq.com) (free) — runs Llama 3.3 70B
- `rich` for terminal output

## Setup

1. Clone the repo
2. Install dependencies:
   ```bash
   pip install groq rich python-dotenv json-repair
   ```
3. Run it — you'll be prompted to enter your Groq API key on first launch:
   ```bash
   cd jobscore
   python main.py
   ```

## Usage

Paste any Upwork job posting when prompted, type `@@` on a new line, and hit Enter.

```
Paste the job posting below. Type @@ on a new line and press Enter to submit.

[paste job here]
@@
```

You'll get a score breakdown and a proposal in the terminal. Type `y` to score another job or `n` to exit.

## Notes

- Proposals are tuned for a specific voice and project history — edit `prompts/proposal_prompt.txt` to match your own
- Scoring criteria in `prompts/score_prompt.txt` are tuned for a Python/Web3/Django skill set — adjust to yours
- Your API key is saved to `jobscore/.env` after first entry
