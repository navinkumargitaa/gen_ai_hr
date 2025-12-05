import json
import json5
from prompts.prompt_loader import load_prompt


class ResumeAnalyzer:

    def __init__(self, gpt):
        self.gpt = gpt
        self.system_prompt = load_prompt("/home/navin/work/Training/Courses/GEN_AI/genai_hr/resume_anlyzer_gpt/data/prompt_template/system_prompt.txt")
        self.extraction_prompt = load_prompt("/home/navin/work/Training/Courses/GEN_AI/genai_hr/resume_anlyzer_gpt/data/prompt_template/extraction_prompt.txt")

    def _clean_output(self, text):
        """Remove markdown, fences, and unwanted text."""
        if not text:
            return ""

        text = text.strip()

        # Strip markdown fences like ```json
        if text.startswith("```"):
            text = text.strip("`")
            text = text.replace("json", "").strip()

        return text

    def extract_info(self, resume_text):
        user_prompt = (
            f"Resume:\n\n{resume_text}\n\n"
            f"{self.extraction_prompt}"
        )

        raw_output = self.gpt.run(self.system_prompt, user_prompt)
        cleaned = self._clean_output(raw_output)

        if not cleaned:
            raise ValueError("❌ Model returned empty output. Cannot parse JSON.")

        # Try strict JSON first
        try:
            return json.loads(cleaned)
        except json.JSONDecodeError:
            print("\n⚠ RAW LLM OUTPUT (INVALID JSON):\n", cleaned)
            print("Attempting json5 recovery...\n")
            return json5.loads(cleaned)

    # -----------------------------------------------------------
    # NEW: CREATE REPORT
    # -----------------------------------------------------------
    def create_report(self, extracted_data, scoring_data):
        """
        Generates a clean human-readable report by combining
        extracted resume info + scoring results.
        """

        report = []
        report.append("======================================")
        report.append("        📄 CANDIDATE SUMMARY")
        report.append("======================================\n")

        # Candidate name (handle key mismatch)
        name = (
            extracted_data.get("Full Name") or 
            extracted_data.get("Name") or 
            "Not Provided"
        )
        report.append(f"Name: {name}\n")

        report.append("======================================")
        report.append("        🧮 SCORECARD RESULTS")
        report.append("======================================\n")

        report.append(json.dumps(scoring_data, indent=4))

        return "\n".join(report)
