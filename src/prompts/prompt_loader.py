import os

# This finds:  src/prompts.py → src/ → project root
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_prompt(relative_path):
    full_path = os.path.join(ROOT_DIR, relative_path)

    if not os.path.exists(full_path):
        raise FileNotFoundError(f"Prompt not found: {full_path}")

    with open(full_path, "r", encoding="utf-8") as f:
        return f.read()
