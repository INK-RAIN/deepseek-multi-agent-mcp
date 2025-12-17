from agents.base_agent import BaseAgent, retry

class PolishingAgent(BaseAgent):
    def __init__(self):
        super().__init__("PolishingAgent", "You are a professional editor. Your goal is to polish the article based on feedback and produce the final version.")

    @retry(max_retries=3)
    def process(self, draft, feedback):
        print(f"[{self.name}] Polishing article...")
        
        messages = [
            {"role": "system", "content": self.construct_system_prompt()},
            {"role": "user", "content": f"Based on the draft and the feedback provided, rewrite and polish the article to produce the final version.\n\nDraft:\n{draft}\n\nFeedback:\n{feedback}"}
        ]
        
        response = self.llm.chat_completion(messages)
        print(f"[{self.name}] Polishing completed.")
        return response
