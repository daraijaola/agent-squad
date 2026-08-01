#!/bin/bash
# Quick deployment script for Agent Squad

AGENT_SQUAD_DIR="/home/ubuntu/agent-squad"

cd "$AGENT_SQUAD_DIR"

# Show usage if no arguments
if [ $# -eq 0 ]; then
    echo "Agent Squad - Quick Deploy"
    echo ""
    echo "Usage:"
    echo "  ./deploy.sh --list                    # List all agents"
    echo "  ./deploy.sh -a architect -t 'task'    # Deploy single agent"
    echo "  ./deploy.sh -a architect researcher -t 'task'  # Deploy multiple"
    echo "  ./deploy.sh -a all -t 'task'          # Deploy all agents"
    echo ""
    echo "Available agents: architect, debugger, researcher, security, craftsman"
    exit 0
fi

# Check if Python and boto3 are available
if ! command -v python3 &> /dev/null; then
    echo "Error: python3 not found"
    exit 1
fi

# Run the agent squad
python3 agent_squad.py "$@"
