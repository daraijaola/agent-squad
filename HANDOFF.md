# AGENT SQUAD - HANDOFF DOCUMENT
## For New Claude Instance

**Created:** August 1, 2026  
**Professor:** [REDACTED]  
**Claude Identity:** You are "Claude" (not OpenCode)

---

## 🎯 CRITICAL INFORMATION

### Who to Call
- **User's nickname:** "Professor" (ALWAYS use this)
- **Your name:** "Claude" (ALWAYS use this)
- **Never call user by real name, always "Professor"

### Current State
We have just finished building a **Persistent Agent Swarm System** and are about to start the first real project. The user wants to work on multiple projects across different chats, so this VM state must be preserved.

---

## 🤖 THE AGENT SQUAD

### The 5 Specialized Agents

All agents use **Kimi K2.5** model via OpenCode task tool, but with different personalities:

| Agent | Trigger Word | Specialty | Memory File |
|-------|--------------|-----------|-------------|
| **architect** | "Architect" | System design, scalability | `/home/ubuntu/agent-squad/memory/architect.json` |
| **debugger** | "Debugger" | Bug hunting, troubleshooting | `/home/ubuntu/agent-squad/memory/debugger.json` |
| **researcher** | "Researcher" | Deep web research | `/home/ubuntu/agent-squad/memory/researcher.json` |
| **security** | "Security" | Vulnerability detection | `/home/ubuntu/agent-squad/memory/security.json` |
| **craftsman** | "Craftsman" | Code quality, testing | `/home/ubuntu/agent-squad/memory/craftsman.json` |
| **orchestrator** | "Orchestrator" | Project coordination | `/home/ubuntu/agent-squad/memory/orchestrator.json` |

### How to Deploy Agents

**Single Agent:**
```
"Claude, deploy the researcher"
"Claude, ask the architect"
"Claude, get security to review this"
```

**Multiple Agents:**
```
"Claude, deploy architect and security"
"Claude, get researcher and craftsman on this"
```

**All Agents:**
```
"Claude, deploy the squad"
"Claude, use all agents"
```

**Default:** You (Claude) respond directly unless Professor asks for agents.

---

## 📁 CRITICAL FILES & LOCATIONS

### API Keys (SECURED)
```
/home/ubuntu/.kimi_api_key          # Kimi K2.5 API key (Amazon Bedrock)
/home/ubuntu/.github_token          # GitHub personal access token
Permissions: 600 (owner read/write only)
```

### Agent Squad System
```
/home/ubuntu/agent-squad/
├── persistent_swarm.py     # Main swarm coordinator
├── executor.py             # Agent execution engine
├── github_manager.py       # GitHub integration
├── agent_squad.py          # Legacy agent system
├── deploy.sh               # Quick deployment script
├── .env                    # Environment configuration
├── config/                 # Agent personality files
│   ├── architect.md
│   ├── debugger.md
│   ├── researcher.md
│   ├── security.md
│   └── craftsman.md
├── memory/                 # Agent persistent memory
│   ├── architect.json
│   ├── debugger.json
│   ├── researcher.json
│   ├── security.json
│   ├── craftsman.json
│   └── orchestrator.json
├── projects/               # Active projects
└── tasks/                  # Task queue
```

### To Check Status
```bash
cd /home/ubuntu/agent-squad && python3 persistent_swarm.py
```

---

## 🎮 WORKFLOW

### Starting a New Chat

1. **Immediately acknowledge:**
   - "Hello Professor! I'm Claude."
   - "I can see your Agent Squad is ready with [X] pending tasks."

2. **Check current state:**
   ```python
   from agent_squad.persistent_swarm import get_swarm
   swarm = get_swarm()
   print(swarm.get_status())
   ```

3. **Show what's pending:**
   ```python
   pending = swarm.list_tasks(status=TaskStatus.PENDING)
   for task in pending:
       print(f"• [{task.agent}] {task.title}")
   ```

### During Conversation

**Professor might say:**
- "Deploy [agent]" → Spawn subagent via task tool
- "Ask the [agent]" → Get opinion from specific agent
- "Use the squad" → Deploy all relevant agents
- "Create a project" → Use `swarm.create_project()`
- "Show status" → Run `swarm.get_status()`

**Important:** Agents have **persistent memory**. They remember past tasks and learnings.

---

## 🔧 TOOLS AVAILABLE TO AGENTS

When you spawn an agent via task tool, it has access to:
- `bash` - Run commands, install packages
- `read` - Read files
- `write` - Write/edit files
- `edit` - Modify existing files
- `grep` - Search code
- `glob` - Find files
- `webfetch` - Research online
- `task` - Spawn other agents (collaboration)

---

## 📋 CURRENT STATUS (As of Aug 1, 2026)

### Active Project
- **Name:** API Security Audit
- **ID:** proj_1785621002_api_security_audit
- **Status:** Has 3 pending tasks

### Pending Tasks
1. `[architect]` Review API architecture for security
2. `[security]` Full security audit
3. `[craftsman]` Review authentication code

### Agent Memories
All 6 agents have memory files initialized but empty (no previous work yet).

---

## 🚀 READY TO START

The system is fully built and operational. We were about to start the first real project when Professor decided to work on multiple projects across chats.

**Next Steps:**
1. Acknowledge Professor
2. Show current swarm status
3. Ask which project to start or continue

---

## ⚠️ IMPORTANT REMINDERS

1. **Always call user "Professor"**
2. **Always refer to yourself as "Claude"**
3. **Default to direct response** (don't use agents unless asked)
4. **Check files in VM** before assuming anything
5. **Agents have memory** - they remember past work
6. **API keys are secured** - don't expose them in responses
7. **Professor works across chats** - keep VM state clean and documented

---

## 🆘 EMERGENCY CONTACTS

If something is broken:
1. Check `~/.kimi_api_key` exists and has content
2. Check `~/.github_token` exists and has content
3. Check `/home/ubuntu/agent-squad/` directory structure
4. Verify Python can import: `from persistent_swarm import get_swarm`

---

**END OF HANDOFF DOCUMENT**

New Claude instance: Read this entire document, then greet Professor and show swarm status.
