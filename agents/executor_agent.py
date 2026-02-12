from playwright.sync_api import sync_playwright

class ExecutorAgent:
    def execute_test(self, url: str, action: str):
        result = {"status": "failed", "logs": ""}
        
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            # Use mobile-like viewport since the screenshot looks like a mobile game
            context = browser.new_context(viewport={"width": 375, "height": 812})
            page = context.new_page()
            
            try:
                page.goto(url)
                page.wait_for_load_state("networkidle")
                page.wait_for_timeout(2000)
                
                # --- AUTO-DETECT LANGUAGE (Must be in Executor too) ---
                try:
                    if page.get_by_text("Choose Your Language", exact=False).is_visible():
                        page.get_by_text("English", exact=False).first.click()
                        page.wait_for_timeout(2000)
                except:
                    pass
                # ------------------------------------------------------

                # --- INTELLIGENT CLICK LOGIC ---
                if "click" in action.lower():
                    # Clean the action text to get just the target (e.g., "5")
                    target_text = action.split("Click")[-1].strip().replace("'", "").replace('"', '')
                    
                    # SMART LOGIC: Is it a number?
                    is_number = target_text.isdigit()
                    
                    # 1. Try finding by ROLE (Button)
                    # If it's a number, use EXACT match (so '5' doesn't match '15')
                    # If it's text (like 'Start'), use FUZZY match
                    button = page.get_by_role("button", name=target_text, exact=is_number)
                    
                    # 2. Fallback to TEXT locator
                    if not button.is_visible():
                        # "visible=true" ignores hidden popups
                        locator = page.get_by_text(target_text, exact=is_number).locator("visible=true").first
                    else:
                        locator = button

                    # Execution
                    if locator.count() > 0:
                        locator.highlight() # Visual debug
                        locator.click(timeout=5000)
                        result["logs"] = f"Successfully clicked: '{target_text}' (Exact Match: {is_number})"
                    else:
                        raise Exception(f"Could not find visible element: '{target_text}'")

                page.wait_for_timeout(2000) # Wait for game reaction
                page.screenshot(path="artifacts/after_action.png")
                result["status"] = "passed"
                
            except Exception as e:
                result["status"] = "failed"
                result["logs"] = str(e)
                page.screenshot(path="artifacts/error_screenshot.png")
                
            browser.close()
            return result