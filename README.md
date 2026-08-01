# Agent Squad

**5 Specialized AI Agents for Professor, coordinated by Claude**

## The Squad

| Agent | Specialty | Best For |
|-------|-----------|----------|
| **The Architect** | System design & scalability | Architecture decisions, tech stack choices |
| **The Debugger** | Bug hunting & troubleshooting | Error analysis, root cause investigation |
| **The Researcher** | Deep web research | Documentation, tech comparisons, trends |
| **The Security Agent** | Security & vulnerabilities | Security reviews, threat modeling |
| **The Craftsman** | Code quality & craftsmanship | Clean code, testing, refactoring |

## Quick Start

```bash
# List all agents
./deploy.sh --list

# Deploy single agent
./deploy.sh -a architect -t "Design a real-time chat system"

# Deploy multiple agents
./deploy.sh -a researcher security -t "Evaluate WebSocket security"

# Deploy all agents
./deploy.sh -a all -t "Review this codebase"

# With context (file path or description)
./deploy.sh -a debugger -t "Find the bug" -c "Error: Connection timeout in line 45"
```

## Using with Claude

When working with me (Claude), you can say:

- **"Deploy the Researcher"** - I'll spawn the research agent
- **"Get Architect and Security opinions"** - I'll run both and synthesize
- **"Use all agents"** or **"Deploy the squad"** - Full team analysis
- **"Debugger, find this bug"** - Direct agent command

Default behavior: You get me (Claude) directly unless you specifically ask for agents.

## Agent Personalities

Each agent has a detailed persona file in `config/`:
- `architect.md` - System design philosophy
- `debugger.md` - Debugging methodology
- `researcher.md` - Research framework
- `security.md` - Security assessment approach
- `craftsman.md` - Code quality principles

## Requirements

- Python 3.8+
- `boto3` (AWS SDK)
- Kimi K2.5 API key saved in `~/.kimi_api_key`

## Installation

```bash
cd /home/ubuntu/agent-squad
pip3 install boto3

# Verify
./deploy.sh --list
```

## How It Works

1. **You give me (Claude) a task**
2. **You optionally say "use agents"**
3. **I deploy the right specialist(s)** via the Agent Squad system
4. **Each agent uses Kimi K2.5 via Amazon Bedrock** with their unique persona
5. **I synthesize their outputs** into a coherent response

## Configuration

API key location: `/home/ubuntu/.kimi_api_key`

To update: `echo "NEW_KEY" > ~/.kimi_api_key`

---

**Built for Professor. Powered by Kimi K2.5.**
