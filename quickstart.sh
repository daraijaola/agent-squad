#!/bin/bash
# Quick start script for new Claude instances
# Run this to get up to speed quickly

echo "🚀 AGENT SQUAD QUICK START"
echo "=========================="
echo ""

cd /home/ubuntu/agent-squad

echo "Checking system status..."
echo ""

# Check API keys
if [ -f ~/.kimi_api_key ]; then
    echo "✓ Kimi API key: Present"
else
    echo "✗ Kimi API key: MISSING"
fi

if [ -f ~/.github_token ]; then
    echo "✓ GitHub token: Present"
else
    echo "✗ GitHub token: MISSING"
fi

echo ""
echo "Agent Squad Status:"
python3 persistent_swarm.py

echo ""
echo "=========================="
echo "To deploy agents: ./deploy.sh -a [agent] -t 'task'"
echo "To check status: python3 persistent_swarm.py"
echo ""
echo "Remember: Call user 'Professor', you are 'Claude'"
