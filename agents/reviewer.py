from agents.base_agent import BaseAgent, retry

class ReviewerAgent(BaseAgent):
    def __init__(self):
        super().__init__("ReviewerAgent", "You are a critical editor and reviewer. Your goal is to review articles for clarity, accuracy, flow, and engagement.")

    @retry(max_retries=3)
    def process(self, draft):
        print(f"[{self.name}] Reviewing draft...")
        
        messages = [
            {"role": "system", "content": self.construct_system_prompt()},
            {"role": "user", "content": f"Review the following article draft. Provide constructive feedback and list specific areas for improvement. Do not rewrite the article yet, just provide feedback.\n\nDraft:\n{draft}"}
        ]
        
        response = self.llm.chat_completion(messages)
        print(f"[{self.name}] Review completed.")
        return response
