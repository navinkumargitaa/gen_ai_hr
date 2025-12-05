import json
from resume_loader import ResumeLoader
from gpt_client import GPTClient
from analyzer import ResumeAnalyzer
from scoring import ScoringEngine

def main():
    print("🚀 Running Resume Analyzer (Gemini FREE Version)...")

    resume_text = ResumeLoader.load_text("/home/navin/work/Training/Courses/GEN_AI/genai_hr/resume_anlyzer_gpt/data/sample_resume.txt")
    jd_text = ResumeLoader.load_job_description("/home/navin/work/Training/Courses/GEN_AI/genai_hr/resume_anlyzer_gpt/data/sample_job_description.txt")

    gpt = GPTClient()
    analyzer = ResumeAnalyzer(gpt)

    extracted_info = analyzer.extract_info(resume_text)
    with open("output/extracted_info.json", "w") as f:
        json.dump(extracted_info, f, indent=4)

    print("✔ Extracted resume details!")

    scoring_engine = ScoringEngine(gpt)
    scoring_data = scoring_engine.score_candidate(extracted_info, jd_text)

    with open("output/candidate_score.json", "w") as f:
        json.dump(scoring_data, f, indent=4)

    print("✔ Generated candidate score!")

    report = analyzer.create_report(extracted_info, scoring_data)
    with open("output/final_report.txt", "w") as f:
        f.write(report)

    print("\n🎉 Final HR Report Generated in output folder!")

if __name__ == "__main__":
    main()
