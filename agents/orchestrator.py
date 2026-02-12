import json
from agents.observer_agent import ObserverAgent
from agents.planner_agent import PlannerAgent
from agents.ranker_agent import RankerAgent
from agents.executor_agent import ExecutorAgent

class Orchestrator:
    def run(self, url: str):
        results = {"url": url, "tests": []}
        
        print("👀 Observing Game...")
        observer = ObserverAgent()
        desc, _ = observer.analyze_game(url)
        
        print("📝 Planning Tests...")
        planner = PlannerAgent()
        raw_tests = planner.plan_tests(desc)
        
        print("⭐ Ranking Tests...")
        ranker = RankerAgent()
        top_tests = ranker.rank_tests(raw_tests)
        
        print("🚀 Executing Tests...")
        executor = ExecutorAgent()
        for test in top_tests:
            print(f"   Running Test {test.get('id')}...")
            outcome = executor.execute_test(url, test.get('action'))
            test["result"] = outcome
            results["tests"].append(test)
            
        # Save Report
        with open("artifacts/report.json", "w") as f:
            json.dump(results, f, indent=2)
            
        return results