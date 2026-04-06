# ============================================================
# DEMO 03 — Bad vs Good Prompt Comparison
# ============================================================
# TRAINER SCRIPT:
#
# This demo has TWO files side by side:
#   - bad_prompt_context.py   ← open first
#   - good_prompt_context.py  ← open second
#
# STEP 1 — Bad prompt (4 min)
#   - Open bad_prompt_context.py
#   - Position cursor at the # TODO line
#   - Say: "I'll let Copilot complete this with minimal context"
#   - Watch the generic suggestion appear
#   - Accept it and show the output
#   - Say: "Functional? Maybe. Production-ready? No."
#     "No error handling. No logging. No retry logic. No typing."
#
# STEP 2 — Good prompt (4 min)
#   - Open good_prompt_context.py
#   - Position cursor at # TODO line
#   - Say: "Same task. Watch what changes when context is rich."
#   - Let Copilot generate — compare the quality difference
#   - Highlight: type hints, error handling, retry, logging
#
# STEP 3 — Discussion (2 min)
#   - Ask audience: "What did we add to the second file?"
#     Answer: imports of existing classes, docstring with constraints,
#     type hints, existing codebase context
#   - Key message: "Copilot is only as good as the context you give it.
#     Context is the leverage."
# ============================================================


# ============================================================
# FILE A — BAD PROMPT CONTEXT (minimal context = generic output)
# ============================================================

# No imports
# No type hints
# No docstring
# No reference to existing classes

def send_notification(user, message):
    # TODO: send email notification to user
    pass




# ============================================================
# FILE B — GOOD PROMPT CONTEXT (rich context = expert output)
# Open good_prompt_context.py to see the difference
# ============================================================
