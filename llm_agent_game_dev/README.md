# Multi‑Agent Game Development System with LangGraph

This project implements a multi‑agent collaborative system that designs, writes, tests, and iteratively improves a Chrome Dino‑style game in Pygame. Four AI agents (Director, Architect, Engineer, QA, Scorer) work together with human‑in‑the‑loop feedback, using LangGraph to orchestrate the workflow.

## Key Skills Demonstrated

- Agentic AI / LLM orchestration with LangGraph (state graphs, conditional edges, checkpointing)
- Multi‑agent collaboration – each agent has a distinct role (requirements, design, coding, QA, scoring)
- Code generation – LLM produces working Python/Pygame code from natural language specifications
- Human‑in‑the‑loop – user can test generated games, provide feedback, and decide when to stop
- Iterative improvement – QA feedback drives code fixes across multiple cycles
- Integration with Databricks Foundation Model API – calling LLM endpoints (Llama, GPT‑OSS)
- File I/O and subprocess execution – saving and running generated code

## Tech Stack

- Agent orchestration: LangGraph, StateGraph, MemorySaver
- LLM interface: Databricks Foundation Model API (or any OpenAI‑compatible endpoint)
- Game generation: Pygame (generated code runs in subprocess)
- Code execution: subprocess, file I/O
- Language: Python 3.12+

## Agent Roles and Workflow

The system follows a directed acyclic graph (DAG) with conditional loops:

START → Director → Architect → Engineer → FileWriter → RunCode → QA → Scorer → [Continue / END]

- Director: Takes natural language prompt from user (e.g., "build a dino game")
- Architect: Produces a detailed system design document (constants, classes, game loop, scoring)
- Engineer: Writes complete, runnable Pygame code following the design + shape‑based visuals
- FileWriter: Saves the code to /tmp/dino_runner.py
- RunCode: Executes the game (human decides whether to run) – captures output & errors
- QA: Checks the game against a feature checklist (jump, duck, obstacles, collision, scoring, restart)
- Scorer: Assigns a score (1‑10) based on playability and feature completeness
- Human: Decides after each iteration whether to continue fixing or finalise

## Design Constraints (Embedded in Agent Prompts)

- No external assets – draw everything with Pygame shapes (rects, circles, ellipses)
- Visuals: Dino (green rects + eye + alternating legs), Cactus (dark green rect with arms), Pterodactyl (brown ellipse + alternating wings)
- Gameplay: jump (Space/Up), duck (Down), gravity, ground obstacles, flying obstacles, score, high score, game over screen, R to restart
- Collision: pixel‑perfect with inflated hitboxes for fairness
- Speed: increases over time; obstacles spawn every 80‑130 frames

## Results from a Sample Run

- Iteration 1 – game generated but had syntax errors (invalid escape sequences in LLM output).
- Iteration 2 – after QA feedback, Engineer fixed syntax; game ran successfully for 10 seconds.
- Final score – 9/10 (all core features working, minor polish issues).
- The workflow completed after two iterations with human approval.

## How to Run

First, install dependencies:

    pip install langgraph langchain-core langgraph-checkpoint pygame

Then run the notebook:

    jupyter notebook 24030009_PA4.ipynb

Note: The script is designed for Databricks notebooks. To run elsewhere, replace `call_llm()` with your preferred LLM client (OpenAI, Anthropic, etc.). The agents expect a function that takes `(system_prompt, user_prompt)` and returns a string.

## File Structure

    llm_agent_game_dev/
    ├── 24030009_PA4.ipynb           # Full agent workflow
    ├── 24030009_dino_runner.py      # Final generated game (downloadable)
    └── README.md                    # This file

## Why This Matters

Agentic AI is a rapidly growing area. This project demonstrates:

- Practical LLM agent engineering – not just calling an API, but building a stateful multi‑agent system
- Code generation and iterative refinement – showing how LLMs can write and debug real applications
- Human‑AI collaboration – the user tests games and decides when quality is sufficient
- LangGraph proficiency – a popular framework for building reliable, controllable agents

It complements your deep learning portfolio by adding LLM agent / workflow orchestration skills – valuable for roles involving generative AI applications, AI‑assisted development, or LLM pipelines.