import argparse
from orchestrator import Orchestrator

def main():
    parser = argparse.ArgumentParser(description="Multi-Agent Collaboration System")
    parser.add_argument("--query", type=str, help="User question or topic", default="帮我写一篇关于AI Agent的文章")
    args = parser.parse_args()

    orchestrator = Orchestrator()
    final_output = orchestrator.run(args.query)

    print("\n" + "="*50)
    print("FINAL OUTPUT")
    print("="*50)
    print(final_output)

if __name__ == "__main__":
    main()
