from utils.llm import get_llm
from langchain.prompts import PromptTemplate

class AnalyzerAgent:
    def analyze_result(self, action: str, pre_dom: str, post_dom: str):
        """
        Compares DOM state before and after action to determine success.
        """
        llm = get_llm("llama3")
        
        template = """
        You are a Test Validator. 
        Action Performed: {action}
        
        State BEFORE Action (DOM Snippet):
        {pre_dom}
        
        State AFTER Action (DOM Snippet):
        {post_dom}
        
        Did the action cause a meaningful change or the expected outcome?
        Return ONLY a JSON object with:
        "verdict": "pass" or "fail",
        "reason": "short explanation"
        """
        
        prompt = PromptTemplate(
            template=template, 
            input_variables=["action", "pre_dom", "post_dom"]
        )
        
        # Truncate DOMs to avoid token limits (very important for local LLMs)
        chain = prompt | llm
        try:
            response = chain.invoke({
                "action": action, 
                "pre_dom": pre_dom[:500], 
                "post_dom": post_dom[:500]
            })
            # Clean up response to ensure valid JSON (LLMs sometimes add markdown)
            clean_json = response.replace("```json", "").replace("```", "").strip()
            return clean_json
        except Exception as e:
            return {"verdict": "error", "reason": str(e)}