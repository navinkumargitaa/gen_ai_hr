class ResumeLoader:

    @staticmethod
    def load_text(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    @staticmethod
    def load_job_description(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
