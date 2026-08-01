# Swarms Configuration for FocusFeed
# Using Kimi K2.5 via AWS Bedrock MANTLE API (not standard runtime)

import os
from pathlib import Path

# Load API key (MantleApiKey format)
def load_kimi_key():
    key_path = Path.home() / ".kimi_api_key"
    if key_path.exists():
        return key_path.read_text().strip()
    return None

# Swarms Environment Setup for AWS Bedrock MANTLE
# CRITICAL: Use bedrock-mantle endpoint, not bedrock-runtime

os.environ["OPENAI_API_KEY"] = load_kimi_key() or ""
# Mantle uses OpenAI-compatible API at this endpoint
os.environ["OPENAI_BASE_URL"] = "https://bedrock-mantle.us-east-1.api.aws/v1"

# Alternative direct configuration
os.environ["AWS_BEARER_TOKEN_BEDROCK"] = load_kimi_key() or ""

# Swarms Settings
os.environ["WORKSPACE_DIR"] = "/home/ubuntu/agent-squad/workspace"
os.environ["SWARMS_LOG_LEVEL"] = "INFO"

print("✓ Swarms configured for AWS Bedrock MANTLE")
print(f"✓ API Key loaded: {'Yes' if os.environ.get('OPENAI_API_KEY') else 'No'}")
print(f"✓ Base URL: {os.environ.get('OPENAI_BASE_URL')}")
print("✓ Model: moonshotai.kimi-k2.5")
