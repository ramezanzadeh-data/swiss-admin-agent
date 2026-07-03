from src.core.gemini_client import ask_gemini


class IntentAgent:
    def run(self, user_input: str):

        prompt = f"""
You are an intent classification system for Swiss administrative requests.

Classify the user request into EXACTLY ONE label:

- registration
- work_permit
- health_insurance
- tax
- general_admin

Rules:
- Output ONLY the label
- No explanation
- No punctuation
- No extra text

User input:
{user_input}
"""

        result = ask_gemini(prompt)

        # safety cleanup (Gemini sometimes adds whitespace/newlines)
        return result.strip().lower()
