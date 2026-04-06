# ⚠️  THIS FILE IS EXCLUDED VIA .copilotignore
# ============================================================
# TRAINER: This folder (demo_secrets/) is listed in .copilotignore
#
# GOVERNANCE DEMO — How to show this live:
#
# STEP 1: Open this file in VS Code
# STEP 2: Note VS Code shows a warning banner:
#         "This file is excluded from Copilot"
# STEP 3: Open a NEW file outside this folder
# STEP 4: Try to reference STRIPE_SECRET_KEY in a prompt
#         Copilot will NOT include this file's content in context
#
# This demonstrates content exclusions working in real-time.
# ============================================================

# Fake credentials — SAFE FOR DEMO, never use real keys here
STRIPE_SECRET_KEY = "sk_live_DEMO_FAKE_KEY_abc123xyz789"
DATABASE_URL = "postgresql://admin:FAKE_PASS_123@prod-db.internal:5432/enterprise_db"
AWS_SECRET_ACCESS_KEY = "DEMO/FAKE+AWSSecretKey+ForTrainingOnly"
JWT_SECRET = "DEMO_JWT_SECRET_not_real_training_only_abc123"
