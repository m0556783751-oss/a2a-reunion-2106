"""Vercel entry point. Env vars: AGENT_TOKEN (the password you invent) and an AI key: OPENAI_API_KEY (used first), ANTHROPIC_API_KEY or GEMINI_API_KEY.
Optional: ARENA_URL (instead of arena_url.txt), AGENT_MODEL, AGENT_CONFIG (JSON answers that replace agent_config.json)."""
import json, os, pathlib
import brain
from resident_agent import build_agent

HERE = pathlib.Path(__file__).parent
answers = json.loads(os.environ.get("AGENT_CONFIG") or (HERE / "agent_config.json").read_text(encoding="utf-8"))
arena = (os.environ.get("ARENA_URL") or (HERE / "arena_url.txt").read_text(encoding="utf-8")).strip().rstrip("/")
app = build_agent(answers, os.environ.get("AGENT_TOKEN", ""), brain, arena, secret=os.environ.get("OPENAI_API_KEY") or os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("GEMINI_API_KEY", ""))
