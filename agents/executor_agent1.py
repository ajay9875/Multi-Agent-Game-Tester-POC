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
                
                # --- AUTO-DETECT LANGUAGE ---
                try:
                    if page.get_by_text("Choose Your Language", exact=False).is_visible():
                        page.get_by_text("English", exact=False).first.click()
                        page.wait_for_timeout(2000)
                except:
                    pass
                # ----------------------------

                # --- INTELLIGENT ACTION LOGIC (MERGED) ---
                action_lower = action.lower()
                
                # Support both "click" and "tap" verbs
                if "click" in action_lower or "tap" in action_lower:
                    
                    # 1. Extract target text
                    if "click" in action_lower:
                        target_text = action_lower.split("click")[-1].strip()
                    else:
                        target_text = action_lower.split("tap")[-1].strip()
                        
                    target_text = target_text.replace("'", "").replace('"', '')
                    
                    # 2. SMART LOGIC: Is it a number?
                    is_number = target_text.isdigit()
                    
                    # 3. Try finding the element
                    # If number, use EXACT match. If text, use FUZZY match.
                    button = page.get_by_role("button", name=target_text, exact=is_number)
                    
                    # Fallback to general text if button not found
                    if not button.is_visible():
                        locator = page.get_by_text(target_text, exact=is_number).locator("visible=true").first
                    else:
                        locator = button

                    # 4. Execution
                    if locator.count() > 0:
                        locator.highlight() # Visual debug
                        locator.click(timeout=5000)
                        result["logs"] = f"Successfully tapped/clicked: '{target_text}' (Exact Match: {is_number})"
                        result["status"] = "passed"
                    else:
                        raise Exception(f"Could not find visible element: '{target_text}'")
                        
                else:
                    result["logs"] = f"Unknown action verb in: '{action}'"

                # --- ROBUSTNESS: WAIT FOR ANIMATION & SAVE PROOF ---
                print("   [Executor] Waiting for game animation...")
                page.wait_for_timeout(4000) # Wait 4s for animation to finish
                
                # Save with unique filename so you see history (e.g., test_Tap_5.png)
                screenshot_filename = f"artifacts/test_{action.replace(' ', '_')}.png"
                page.screenshot(path=screenshot_filename)
                
                # Also save as 'after_action.png' for the UI to show the latest state
                page.screenshot(path="artifacts/after_action.png")
                # ---------------------------------------------------
                
            except Exception as e:
                result["status"] = "failed"
                result["logs"] = str(e)
                page.screenshot(path="artifacts/error_screenshot.png")
                
            browser.close()
            return result