#!/usr/bin/env bash
# ============================================================
# DEMO 06 — GitHub Copilot CLI Usage
# ============================================================
# TRAINER SCRIPT:
#
# Pre-requisite: gh copilot extension installed
#   Install: gh extension install github/gh-copilot
#   Authenticate: gh auth login
#
# Open this file and run each command block live in terminal.
# Maximise terminal window for visibility.
#
# STEP 1 — Introduce CLI (1 min)
#   Say: "Most developers use Copilot only in the IDE.
#         Copilot CLI brings the same intelligence to your terminal.
#         Think: 'natural language to shell command.'"
#   Show: gh copilot --help
#
# STEP 2 — Basic command translation (2 min)
#   Run each `gh copilot suggest` command below.
#   Show how Copilot explains AND generates the command.
#
# STEP 3 — DevOps automation example (2 min)
#   Use the complex ask below — show a multi-step command.
#   Key message: "This eliminates the cognitive load of
#   memorising exact syntax for 10 different CLIs."
# ============================================================


echo "============================================="
echo " DEMO 06: GitHub Copilot CLI"
echo "============================================="
echo ""

# ── BLOCK 1: Install & verify ─────────────────────────────
echo "--- Installing Copilot CLI extension ---"
echo "Command: gh extension install github/gh-copilot"
echo "(Run manually if not installed)"
echo ""


# ── BLOCK 2: Simple command suggestions ──────────────────
echo "--- DEMO: Natural language → shell command ---"
echo ""

echo "ASK 1: Find all Python files modified in the last 7 days"
echo "Command to run live:"
echo '  gh copilot suggest "find all Python files modified in the last 7 days"'
echo ""
echo "Expected output type: shell"
echo "Expected command: find . -name \"*.py\" -mtime -7"
echo ""

echo "ASK 2: Show disk usage of each subdirectory, sorted largest first"
echo "Command to run live:"
echo '  gh copilot suggest "show disk usage of subdirectories sorted by size"'
echo ""

echo "ASK 3: Explain what this command does"
echo "Command to run live:"
echo '  gh copilot explain "find . -type f -name \"*.log\" | xargs grep -l \"ERROR\" | head -20"'
echo ""


# ── BLOCK 3: DevOps automation asks ──────────────────────
echo "--- DEMO: DevOps automation ---"
echo ""

echo "ASK 4: AWS & Kubernetes automation"
echo "Command to run live:"
echo '  gh copilot suggest "list all running pods in the production namespace'
echo '   and show their CPU and memory usage sorted by CPU descending"'
echo ""

echo "ASK 5: Git workflow"
echo "Command to run live:"
echo '  gh copilot suggest "create a git commit with a conventional commit message'
echo '   for changes to the payment service authentication module"'
echo ""

echo "ASK 6: Log analysis (complex)"
echo "Command to run live:"
echo '  gh copilot suggest "search all .log files in /var/log for lines containing ERROR'
echo '   from the last 2 hours, count occurrences per unique error message,'
echo '   and output as a sorted table"'
echo ""


# ── BLOCK 4: Key message ─────────────────────────────────
echo "============================================="
echo " KEY MESSAGE FOR AUDIENCE:"
echo "============================================="
echo ""
echo " Before Copilot CLI:"
echo "   - Google 'find files modified last N days linux'"
echo "   - Stack Overflow for exact syntax"
echo "   - Man pages for flag reference"
echo "   - ~5-10 minutes per one-off command"
echo ""
echo " With Copilot CLI:"
echo "   - Natural language → exact command → run"
echo "   - ~15 seconds"
echo "   - 95% time reduction for infrequent CLI tasks"
echo ""
echo " Enterprise use case: DevOps engineers automate"
echo " incident response runbooks using Copilot CLI"
echo " to generate the exact kubectl, aws, and bash"
echo " commands needed — without context-switching"
echo " to documentation mid-incident."
echo "============================================="
