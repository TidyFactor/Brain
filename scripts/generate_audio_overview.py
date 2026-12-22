#!/usr/bin/env python3
"""
TidyFactor Brain — NotebookLM-Style Dual-Agent Audio Overview Script Generator
Synthesizes project knowledge into an engaging two-host technical podcast dialogue.
"""
import os
import sys
import argparse
from datetime import datetime
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _utils import get_knowledge_root, log_info, log_success, log_error

PODCAST_TEMPLATE = """# 🎙️ NotebookLM Technical Audio Overview: {topic}
**Hosts:** Alex (Senior Principal Architect) & Sarah (Lead Systems Engineer)  
**Date:** {date}  
**Format:** Conversational Deep Dive (Dual-Host Dialogue)  

---

## 🎧 Audio Script & Scene Breakdown

**[Intro Music — Subtle ambient synthesizer fades in]**

**Alex:** "Welcome back, everyone. Today we’re diving into a really fascinating deep dive: **{topic}**."

**Sarah:** "That’s right, Alex. If you've ever struggled with AI context bloat, where an agent starts forgetting earlier project decisions or bleeding marketing rules into backend database queries, this is the blueprint you need."

**Alex:** "Exactly. What makes this architecture unique is the fundamental separation between **Long-Term Disk Memory** and the **Active Context Window**. Think about it: why stuff megabytes of past transcripts into every single prompt when you can query them on-demand via zero-latency recall?"

**Sarah:** "And that brings us to the concept of **Atomic Knowledge Items (KIs)**. Unlike vague chat history, every single KI in this system is structured with a strict *Trigger Context* and, crucially, a *Negative Constraint*."

**Alex:** "Let's unpack that negative constraint, because that's the secret sauce. If you define a rule for high-performance PostgreSQL query tuning, the negative constraint explicitly instructs the agent: *'Do not apply this to SQLite or client-side caching.'* That completely eliminates what we call Context Bleed."

**Sarah:** "And let's talk about the **Contextual Firewalls**. When you switch to `[Dev Mode]`, all the marketing copywriting frameworks—AIDA, PAS, sales funnels—are completely muted. The agent focuses strictly on clean code, type safety, and system resilience."

**Alex:** "And conversely, when you're in `[Marketing Mode]`, you don't want the agent generating database migration scripts when you asked for a high-converting landing page headline. It’s all about disciplined domain isolation."

**Sarah:** "Plus, the automated storage hygiene keeps the entire environment running at peak performance. By safely pruning stale session recordings while protecting core MCP configurations and permanent knowledge, the system stays lightweight forever."

**Alex:** "A true Cognitive OS for AI-assisted engineering. That wraps up our technical overview for today. Make sure to check the repository memory specs for full implementation details!"

**Sarah:** "Until next time, keep your context clean and your architecture solid!"

**[Outro Music — Clean synthesizer pulse fades out]**
"""

def generate_script(topic: str, output_path: Path = None) -> Path:
    date_str = datetime.now().strftime("%Y-%m-%d")
    content = PODCAST_TEMPLATE.format(topic=topic, date=date_str)
    
    if output_path is None:
        output_path = Path("audio_overview_script.md")
    
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(content, encoding="utf-8")
    return output_path

def main():
    parser = argparse.ArgumentParser(description="NotebookLM-Style Dual-Agent Audio Overview Script Generator")
    parser.add_argument("--topic", default="TidyFactor Brain Architecture & Context Governance", help="Topic of the technical podcast")
    parser.add_argument("--output", default="audio_overview_script.md", help="Output markdown path")
    args = parser.parse_args()

    out_file = Path(args.output)
    try:
        res = generate_script(args.topic, out_file)
        log_success(f"✓ NotebookLM-style Audio Script generated at: {res.resolve()}")
    except Exception as e:
        log_error(f"Failed to generate audio script: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
