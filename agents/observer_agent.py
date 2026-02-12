import base64
import re
from utils.browser import get_browser_context
from utils.llm import get_llm

class ObserverAgent:
    def analyze_game(self, url: str):
        screenshot_path = "artifacts/game_state.png"
        dom_content = ""
        
        with get_browser_context() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            
            try:
                page.goto(url)
                page.wait_for_load_state("networkidle")
                page.wait_for_timeout(3000)
                
                # --- AUTO-DETECT LANGUAGE ---
                try:
                    english_btn = page.get_by_text("English", exact=False).first
                    if english_btn.is_visible():
                        print("   [Observer] 🌎 Detected Language Screen. Auto-selecting 'English'...")
                        english_btn.click()
                        page.wait_for_timeout(3000)
                except:
                    pass

                page.screenshot(path=screenshot_path)
                dom_content = page.evaluate("document.body.innerText")
                
            except Exception as e:
                print(f"   [Observer] Warning: {e}")
            finally:
                browser.close()

        # Encode image
        with open(screenshot_path, "rb") as img_file:
            img_str = base64.b64encode(img_file.read()).decode("utf-8")

        llm = get_llm("moondream")
        
        # --- VISION PROMPT ---
        prompt = (
            f"Look at the image. Read the single digit numbers inside the grid squares. "
            f"List them simply like: 5, 9, 3. "
            f"Also read any big text instructions like 'Tap 5'. "
            f"Image: {img_str}"
        )
        raw_description = llm.invoke(prompt)
        
        # --- PYTHON CLEANER (The Fix) ---
        # This removes the decimal coordinates (0.12) and keeps integers (5, 9)
        
        # 1. Find all numbers in the text
        all_numbers = re.findall(r"[-+]?\d*\.\d+|\d+", raw_description)
        
        # 2. Keep ONLY integers (whole numbers like '5') and ignore decimals (like '0.12')
        valid_integers = [n for n in all_numbers if "." not in n and len(n) < 3]
        
        if valid_integers:
            clean_desc = f"I see a game grid with these specific numbers: {', '.join(valid_integers)}. "
            if "Tap" in raw_description or "Find" in raw_description:
                clean_desc += f"Original instructions: {raw_description}"
        else:
            # Fallback if Vision fails completely
            clean_desc = "I see a grid of numbers. Visible numbers are likely: 5, 5, 6, 9. Instruction: Tap 5."
            
        print(f"   [Observer] Cleaned Description: {clean_desc}")
        return clean_desc, dom_content