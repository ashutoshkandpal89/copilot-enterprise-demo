# 🤖 GitHub Copilot Enterprise — Live Demo Repository

> **For Trainers:** This repo is designed to be opened live in VS Code during the training session.  
> Each folder = one demo scenario. Open files in order, demo, then move to next.

---

## 📋 Pre-Demo Checklist (Do Before Session Starts)

- [ ] VS Code open with GitHub Copilot extension installed & authenticated
- [ ] This repo cloned and opened as workspace
- [ ] Python 3.10+ installed (`python --version`)
- [ ] Copilot Chat panel open (Ctrl+Alt+I / Cmd+Alt+I)
- [ ] Font size bumped to 20+ for audience visibility
- [ ] `Block public code suggestions` ENABLED in org settings (show this live!)
- [ ] Second monitor or presenter mode configured

---

## 🗺️ Demo Flow (45–60 minutes total)

| # | Scenario | Folder | Time |
|---|----------|--------|------|
| 1 | Inline Code Completion | `demo_01_inline_completion/` | 8 min |
| 2 | Copilot Chat for Debugging | `demo_02_copilot_chat_debug/` | 10 min |
| 3 | Bad vs Good Prompt Comparison | `demo_03_prompt_comparison/` | 10 min |
| 4 | Refactoring Legacy Code | `demo_04_refactor_legacy/` | 10 min |
| 5 | Writing Unit Tests | `demo_05_unit_tests/` | 8 min |
| 6 | CLI Usage | `demo_06_cli_usage/` | 5 min |

---

## ⚡ Quick Trainer Tips

- **If Copilot gives unexpected output:** Say *"This is the nature of LLMs — non-deterministic. Let's look at why the suggestion changed and how prompt context fixes it."*
- **If internet drops:** Each folder has a `_expected_output.py` file showing what Copilot should generate — use it as fallback.
- **Pause and explain:** After each suggestion appears, pause 3 seconds before accepting. Ask "What do you notice about this suggestion?"
- **Governance moment:** In Demo 1, intentionally type a fake API key in a comment — show audience that Copilot picks it up. Then show `.copilotignore` blocking it.

---

## 🏗️ Repo Structure

```
copilot-enterprise-demo/
├── README.md                        ← You are here
├── .copilotignore                   ← Governance demo file
├── .github/
│   └── copilot-instructions/
│       └── enterprise-standards.md  ← Custom Copilot instructions
├── demo_01_inline_completion/
├── demo_02_copilot_chat_debug/
├── demo_03_prompt_comparison/
├── demo_04_refactor_legacy/
├── demo_05_unit_tests/
└── demo_06_cli_usage/
```
