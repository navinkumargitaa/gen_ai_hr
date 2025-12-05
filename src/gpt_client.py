import yaml
import google.generativeai as genai

class GPTClient:
    def __init__(self, config_path="config/config.yaml"):
        with open(config_path, "r") as f:
            config = yaml.safe_load(f)

        genai.configure(api_key=config["gemini_api_key"])

        self.model_name = config["model"]
        self.temperature = config["temperature"]
        self.max_tokens = config["max_output_tokens"]

        self.model = genai.GenerativeModel(self.model_name)

    def run(self, system_prompt, user_prompt):

        prompt = system_prompt + "\n\n" + user_prompt

        response = self.model.generate_content(
            prompt,
            generation_config={
                "temperature": self.temperature,
                "max_output_tokens": self.max_tokens,
            }
        )

        return response.text
