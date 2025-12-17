from agents import ResearchAgent, WriterAgent, ReviewerAgent, PolishingAgent

class Orchestrator:
    def __init__(self):
        self.researcher = ResearchAgent()
        self.writer = WriterAgent()
        self.reviewer = ReviewerAgent()
        self.polisher = PolishingAgent()

    def run(self, user_query):
        print(f"\n--- Starting Workflow for: {user_query} ---\n")

        # Step 1: Research
        research_findings = self.researcher.process(user_query)
        print("\n[Orchestrator] Research Findings:\n", research_findings[:200] + "...")

        # Step 2: Write
        draft = self.writer.process(research_findings)
        print("\n[Orchestrator] First Draft:\n", draft[:200] + "...")

        # Step 3: Review
        feedback = self.reviewer.process(draft)
        print("\n[Orchestrator] Review Feedback:\n", feedback[:200] + "...")

        # Step 4: Polish
        final_article = self.polisher.process(draft, feedback)
        print("\n[Orchestrator] Final Article:\n", final_article[:200] + "...")
        
        return final_article
