from agents.base_agent import BaseAgent, retry

class WriterAgent(BaseAgent):
    def __init__(self):
        super().__init__("WriterAgent", "You are a skilled content writer. Your goal is to write engaging and well-structured articles based on research.")

    @retry(max_retries=3)
    def process(self, research_material):
        print(f"[{self.name}] Drafting article...")
        
        messages = [
            {"role": "system", "content": self.construct_system_prompt()},
            {"role": "user", "content": f"Based on the following research material, write a complete article:\n\n{research_material}"}
        ]
        
        response = self.llm.chat_completion(messages)
        print(f"[{self.name}] Draft completed.")
        return response
