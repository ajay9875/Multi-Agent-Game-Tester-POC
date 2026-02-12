# 🎮 Multi-Agent Game Tester POC

**Automated QA Testing for Web Games using AI Agents (LangChain + Computer Vision)**

## 📋 Project Overview
This Proof of Concept (POC) demonstrates an autonomous multi-agent system capable of testing web-based puzzle games without human intervention. The system uses **Computer Vision (Moondream)** to "see" the game state and **Local LLMs (Llama 3)** to dynamically plan and execute test cases.

* **Target Game:** [EzyGamers Math Puzzle](https://play.ezygamers.com/) (and similar web-based number games).
* **Tech Stack:** Python, FastAPI, LangChain, Playwright, Moondream (Vision), Llama 3 (Planning).

---

## 🎯 Meeting the Assignment Requirements

This project was built to strictly satisfy the **5-Day Multi-Agent Game Tester POC** requirements.

| Requirement | Implementation Detail | Status |
| :--- | :--- | :--- |
| **Multi-Agent Architecture** | System orchestrated with **Observer**, **Planner**, **Ranker**, and **Executor** agents. | ✅ |
| **Agentic Capabilities** | Uses **Moondream** to visually analyze the game and **Llama 3** to create dynamic plans (not hardcoded scripts). | ✅ |
| **20+ Candidate Test Cases** | **PlannerAgent** generates **20+ test cases** based on the live grid analysis. | ✅ |
| **Top 10 Selection** | **RankerAgent** analyzes the candidates and filters for the **Top 10** most critical tests. | ✅ |
| **Automated Execution** | **ExecutorAgent** (Playwright) runs the top 10 tests, handling game logic like language selection. | ✅ |
| **Artifacts & Reporting** | Captures **step-level screenshots** and generates a **JSON report** with verdicts. | ✅ |
| **Tech Stack** | Backend: **FastAPI**. Frontend: Minimal HTML/JS UI. | ✅ |

---

## 🏗️ System Architecture & Workflow

The system operates in a sequential multi-agent loop:

1.  **👁️ Observer Agent (Vision):**
    * Navigates to the game URL.
    * Handles initial popups (auto-detects and selects "English").
    * Captures a screenshot and uses **Moondream** to describe the game state (e.g., *"I see a grid with numbers 5, 6, 9 and instruction 'Tap 5'"*).

2.  **📝 Planner Agent (Brain):**
    * Receives the visual description.
    * Uses **Llama 3** to generate a broad pool of **20+ candidate test cases** (e.g., "Tap 5", "Click 9", "Click 6").

3.  **⭐ Ranker Agent (Critic):**
    * Evaluates the candidate list.
    * Selects the **Top 10** highest-priority tests for execution.

4.  **🚀 Executor Agent (Action):**
    * Executes the top 10 tests using **Playwright**.
    * **Smart Validation:** Uses robust logic to match "Tap 5" to the exact number element on the grid.
    * **Artifacts:** Captures "Proof" screenshots after every action.

---

## 📂 Repository Structure

```text
game-tester-poc/
├── agents/
│   ├── observer_agent.py   # Vision analysis & navigation
│   ├── planner_agent.py    # Generates 20+ test cases via LLM
│   ├── ranker_agent.py     # Filters candidates to Top 10
│   ├── executor_agent.py   # Playwright automation & validation
│   └── orchestrator.py     # Manages the agent workflow
├── backend/
│   └── main.py             # FastAPI server endpoints
├── frontend/
│   └── index.html          # Minimal UI for control
├── artifacts/              # Screenshots & JSON Reports (Auto-generated)
├── utils/                  # LLM & Browser helpers
└── requirements.txt        # Project dependencies