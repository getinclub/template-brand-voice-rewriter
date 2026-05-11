# Dynamic Brand Voice Rewriter

## Objective
Marketing teams often need identical product content adapted into different tones for various audiences. 

Your goal is to build the prompt generation layer for a CLI tool that takes a dry, technical product description and rewrites it. You must achieve this purely by swapping the **System Prompt** while keeping the User Prompt exactly the same.

You need to write three distinct System Prompts for three different personas:
1. **'gen-z'**: The Gen-Z Influencer (Emoji-heavy, casual, hype).
2. **'cto'**: The Enterprise CTO (Professional, concise, value-focused).
3. **'shakespeare'**: The Shakespearean Poet (Archaic, flowery).

## Instructions
1. Open `personas.py`.
2. Implement the `get_system_prompt(persona)` function to return the correct prompt instructions based on the requested persona string.
3. Your prompt strings should be highly descriptive to properly steer the LLM.
4. Run tests using `pytest` to verify your implementation.

## Setup
```bash
pip install -r requirements.txt
```

## Running Tests
```bash
pytest test_personas.py
```
