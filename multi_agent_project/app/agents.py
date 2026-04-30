import threading
import random

class BaseAgent(threading.Thread):
    def __init__(self, queue):
        super().__init__(daemon=True)
        self.q = queue

    def run(self):
        while True:
            task = self.q.get()
            self.handle(task)
            self.q.task_done()

    def handle(self, task):
        pass


class Planner(BaseAgent):
    def handle(self, task):
        if task["type"] == "PRD":
            print("[Planner] Split task")
            self.q.put({"type": "code"})


class Coder(BaseAgent):
    def handle(self, task):
        if task["type"] == "code":
            print("[Coder] Writing code")
            self.q.put({"type": "review"})


class Reviewer(BaseAgent):
    def handle(self, task):
        if task["type"] == "review":
            print("[Reviewer] Reviewing")
            self.q.put({"type": "test"})


class Tester(BaseAgent):
    def handle(self, task):
        if task["type"] == "test":
            print("[Tester] Testing")
            if random.random() > 0.5:
                print("Pass")
            else:
                print("Fail")
                self.q.put({"type": "fix"})


class Fixer(BaseAgent):
    def handle(self, task):
        if task["type"] == "fix":
            print("[Fixer] Fixing")
            self.q.put({"type": "review"})
