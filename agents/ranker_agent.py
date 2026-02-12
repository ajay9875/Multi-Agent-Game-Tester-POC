from utils.llm import get_llm
from langchain_core.prompts import PromptTemplate
import json
import re

class RankerAgent:
    def rank_tests(self, test_cases: list):
        # --- SPEED & REQUIREMENT OPTIMIZATION ---
        # The assignment requires "Select and execute the top 10".
        # If we have 10 or fewer tests, we don't need to rank them; just run them all.
        if len(test_cases) <= 10:
            print(f"   [Ranker] ⏩ Passing through {len(test_cases)} tests (Requirement is Top 10). Skipping LLM.")
            return test_cases
        # ----------------------------------------

        print(f"   [Ranker] 🧠 Ranking {len(test_cases)} tests to select the Top 10...")
        llm = get_llm("llama3")
        
        template = """
        You are a QA Lead. Your job is to select the BEST 10 test cases from the list below.
        Rank them by critical importance to the game's functionality.
        
        TEST CASES:
        {test_cases}
        
        INSTRUCTIONS:
        1. Select exactly 10 tests.
        2. Return them as a raw JSON list.
        3. Do not add markdown or explanations.
        
        FORMAT:
        [
            {{"id": 1, "action": "...", "expected": "..."}},
            ...
        ]
        """
        
        prompt = PromptTemplate(
            template=template,
            input_variables=["test_cases"]
        )
        
        chain = prompt | llm
        
        try:
            # Convert list to string for the prompt
            response = chain.invoke({"test_cases": json.dumps(test_cases)})
            
            # --- ROBUST JSON CLEANER ---
            # Extract the list [...] from the response
            match = re.search(r'\[.*\]', response, re.DOTALL)
            if match:
                return json.loads(match.group(0))
            else:
                # Fallback: If AI returns bad text, just take the first 10
                print("   [Ranker] JSON parsing failed. Returning top 10 from original list.")
                return test_cases[:10] 
                
        except Exception as e:
            print(f"   [Ranker Error] {e}. Returning top 10 from original list.")
            return test_cases[:10]