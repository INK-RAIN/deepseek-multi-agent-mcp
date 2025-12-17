import time
import functools
from llm_client import LLMClient

def retry(max_retries=3, delay=2):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(self, *args, **kwargs):
            retries = 0
            while retries < max_retries:
                try:
                    return func(self, *args, **kwargs)
                except Exception as e:
                    retries += 1
                    print(f"[{self.name}] Error: {e}. Retrying ({retries}/{max_retries})...")
                    time.sleep(delay)
            raise Exception(f"[{self.name}] Failed after {max_retries} retries.")
        return wrapper
    return decorator

class BaseAgent:
    def __init__(self, name, role_description):
        self.name = name
        self.role_description = role_description
        self.llm = LLMClient()

    def construct_system_prompt(self):
        return f"You are {self.name}. {self.role_description}"

    @retry(max_retries=3)
    def process(self, input_data):
        raise NotImplementedError("Subclasses must implement process method")
