# pyrefly: ignore [missing-import]
import pytest
from personas import get_system_prompt

def test_gen_z_persona():
    prompt = get_system_prompt("gen-z")
    assert prompt is not None, "Prompt for gen-z cannot be None"
    prompt_lower = prompt.lower()
    
    # We expect the prompt to instruct the LLM on its persona
    assert "emoji" in prompt_lower or "casual" in prompt_lower or "hype" in prompt_lower or "gen-z" in prompt_lower, \
        "Prompt must direct the LLM to use Gen-Z style (mention emojis, hype, or casual tone)"

def test_cto_persona():
    prompt = get_system_prompt("cto")
    assert prompt is not None, "Prompt for cto cannot be None"
    prompt_lower = prompt.lower()
    
    assert "professional" in prompt_lower or "concise" in prompt_lower or "value" in prompt_lower or "cto" in prompt_lower, \
        "Prompt must direct the LLM to use CTO style (mention professional, concise, or value-focused)"

def test_shakespeare_persona():
    prompt = get_system_prompt("shakespeare")
    assert prompt is not None, "Prompt for shakespeare cannot be None"
    prompt_lower = prompt.lower()
    
    assert "archaic" in prompt_lower or "flowery" in prompt_lower or "shakespeare" in prompt_lower or "poet" in prompt_lower, \
        "Prompt must direct the LLM to use Shakespearean style (mention archaic, poet, or flowery)"
