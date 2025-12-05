import json
import json5
from prompts.prompt_loader import load_prompt


class ScoringEngine:

    def __init__(self, gpt):
        self.gpt = gpt
        self.system_prompt = load_prompt("/home/navin/work/Training/Courses/GEN_AI/genai_hr/resume_anlyzer_gpt/data/prompt_template/system_prompt.txt")
        self.scoring_prompt = load_prompt("/home/navin/work/Training/Courses/GEN_AI/genai_hr/resume_anlyzer_gpt/data/prompt_template/scoring_prompt.txt")

    def _clean_output(self, text):
        """Clean markdown fences, junk, extra text."""
        if not text:
            return ""

        text = text.strip()

        # Remove markdown fences like ```json
        if text.startswith("```"):
            text = text.strip("`")
            text = text.replace("json", "").strip()

        return text

    def score_candidate(self, extracted_data, jd_text):

        user_prompt = f"""
Extracted Candidate Data:
{json.dumps(extracted_data, indent=4)}

Job Description:
{jd_text}

{self.scoring_prompt}
"""

        output = self.gpt.run(self.system_prompt, user_prompt)
        cleaned = self._clean_output(output)

        if not cleaned:
            raise ValueError("❌ Model returned empty output for scoring.")

        # First try: strict JSON
        try:
            return json.loads(cleaned)

        except json.JSONDecodeError:
            print("\n⚠ RAW SCORING OUTPUT (INVALID JSON):\n")
            print(cleaned)
            print("\n⚠ Attempting json5 recovery...\n")

            # Fallback: json5 parser
            return json5.loads(cleaned)
