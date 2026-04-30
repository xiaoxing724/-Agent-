from .agents import Planner, Coder, Reviewer, Tester, Fixer
from queue import Queue

def run_pipeline():
    q = Queue()
    agents = [Planner(q), Coder(q), Reviewer(q), Tester(q), Fixer(q)]

    for a in agents:
        a.start()

    q.put({"type": "PRD", "content": "Build API"})
    q.join()
    print("✅ Done")
