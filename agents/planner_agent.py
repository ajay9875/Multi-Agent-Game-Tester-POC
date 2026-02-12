from langchain_core.prompts import PromptTemplate
from utils.llm import get_llm
import json
import re

class PlannerAgent:
    def plan_tests(self, game_description: str):
        llm = get_llm("llama3")
        
        # ... inside planner_agent.py ...
        template = """
        You are a QA Test Automation Agent.
        
        GAME DESCRIPTION:
        {description}
        
        CRITICAL RULES:
        1. IF the game is a Number Grid:
           - You MUST generate at least 20 test cases.
           - Generate a test for EVERY visible number (e.g., "Click 5", "Click 6", "Click 9").
           - If there are fewer than 20 numbers, repeat clicks or check for buttons like "Hint" or "Back".
        
        2. IF there is a tutorial instruction (e.g., "Tap 5"):
           - Test 1 MUST be that instruction.
           
        3. OUTPUT FORMAT:
           - Return ONLY a raw JSON list.
        
        REQUIRED JSON STRUCTURE:
        [
            {{"id": 1, "action": "Tap 5", "expected": "Tile selected"}},
            {{"id": 2, "action": "Click 6", "expected": "Tile selected"}},
            ...
            {{"id": 20, "action": "Click 9", "expected": "Tile selected"}}
        ]
        """
        
        prompt = PromptTemplate(
            template=template,
            input_variables=["description"]
        )
        
        chain = prompt | llm
        try:
            response = chain.invoke({"description": game_description})
            print(f"   [Planner Raw Output] {response}") # Debugging
            
            # --- CLEANER LOGIC ---
            # 1. Extract JSON
            match = re.search(r'\[.*\]', response, re.DOTALL)
            if match:
                json_str = match.group(0)
                tests = json.loads(json_str)
                
                # 2. EMERGENCY SANITY CHECK
                # If the AI was stupid and still said "Click Start" for a number game, fix it.
                if "number" in game_description.lower() or "grid" in game_description.lower():
                    if tests[0]["action"].lower() == "click start":
                        print("   [Planner] Detected hallucinated 'Start' button. Fixing test plan...")
                        tests[0]["action"] = "Click 5" # Force correct tutorial action
                        
                return tests
            else:
                raise ValueError("No JSON found")
                
        except Exception as e:
            print(f"   [Planner Error] {e}. Using Fallback Plan.")
            # Fallback Plan for this specific game
            return [
                {"id": 1, "action": "Click 5", "expected": "Tutorial Interaction"},
                {"id": 2, "action": "Click 6", "expected": "Game Interaction"},
                {"id": 3, "action": "Click 9", "expected": "Game Interaction"}
            ]