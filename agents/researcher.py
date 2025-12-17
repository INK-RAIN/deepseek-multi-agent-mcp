from agents.base_agent import BaseAgent, retry

class ResearchAgent(BaseAgent):
    def __init__(self):
        super().__init__("ResearchAgent", "You are an expert researcher. Your goal is to gather comprehensive information on a given topic.")

    @retry(max_retries=3)
    def process(self, topic):
        print(f"[{self.name}] Starting research on: {topic}")
        
        messages = [
            {"role": "system", "content": self.construct_system_prompt()},
            {"role": "user", "content": f"Please research the following topic and provide key points, facts, and structure for an article: '{topic}'. Assume you have access to a vast knowledge base."}
        ]
        
        response = self.llm.chat_completion(messages)
        print(f"[{self.name}] Research completed.")
        return response
