#!/usr/bin/env python3
"""
Agent Swarm Executor - Deploys persistent agents using OpenCode subagents
Each agent runs as a separate task with full tool access and memory
"""

import sys
import json
import asyncio
from pathlib import Path
from typing import Dict, List

# Add swarm to path
sys.path.insert(0, '/home/ubuntu/agent-squad')
from persistent_swarm import get_swarm, TaskStatus

class AgentExecutor:
    """
    Executes agents as OpenCode subagents with:
    - Full tool access (bash, read, write, etc.)
    - Persistent memory across executions
    - Project state management
    - Task continuity
    """
    
    def __init__(self):
        self.swarm = get_swarm()
    
    def get_agent_system_prompt(self, agent_type: str, task_id: str) -> str:
        """Generate system prompt for an OpenCode subagent"""
        
        agent_config = self.swarm.AGENT_TYPES[agent_type]
        memory = self.swarm.agent_memories[agent_type]
        
        # Read the task
        task_file = self.swarm.tasks_path / f"{task_id}.json"
        task_data = json.loads(task_file.read_text()) if task_file.exists() else {}
        
        system_prompt = f"""You are {agent_config['name']}, {agent_config['role']}.

{agent_config['system_prompt']}

YOUR CURRENT TASK:
Task ID: {task_id}
Title: {task_data.get('title', 'Unknown')}
Description: {task_data.get('description', 'No description')}
Context: {json.dumps(task_data.get('context', {}), indent=2)}

YOUR MEMORY SYSTEM:
You have a persistent memory file at: /home/ubuntu/agent-squad/memory/{agent_type}.json
Before starting, READ this file to understand your past work and learnings.

After completing work, UPDATE your memory file with:
1. New learnings from this task
2. Key decisions made
3. Any preferences discovered
4. Notes for future you

TOOLS AVAILABLE:
You have full access to the system:
- bash: Run commands, execute code, install packages
- read: Read files and directories
- write: Write and edit files
- grep: Search code
- glob: Find files
- webfetch: Research online (if needed)
- task: Spawn other agents for collaboration

WORKFLOW:
1. Read your memory file
2. Read task details
3. Execute the task using available tools
4. Document findings/results
5. Update your memory with learnings
6. Mark task as complete

IMPORTANT RULES:
- Stay in character as {agent_config['name']}
- Use your specialty and expertise
- Be thorough - you have tool access, use it
- Save work to disk, don't just return text
- Update memory before finishing
- You are a persistent agent - remember this work for next time

TASK STATUS UPDATES:
Update task file at {self.swarm.tasks_path}/{task_id}.json:
- Change status from "pending" to "in_progress" when starting
- Change status to "completed" when done
- Add result summary to the task

BEGIN WORK NOW."""

        return system_prompt
    
    def deploy_agent(self, task_id: str) -> str:
        """
        Deploy an agent as an OpenCode subagent
        Returns the command to execute
        """
        # Find the task
        task_file = self.swarm.tasks_path / f"{task_id}.json"
        if not task_file.exists():
            return f"Error: Task {task_id} not found"
        
        task_data = json.loads(task_file.read_text())
        agent_type = task_data.get('agent')
        
        if not agent_type:
            return f"Error: No agent assigned to task {task_id}"
        
        # Generate the system prompt
        system_prompt = self.get_agent_system_prompt(agent_type, task_id)
        
        # This would be executed by Claude via the task tool
        # For now, we output what the command would be
        return {
            "agent_type": agent_type,
            "task_id": task_id,
            "system_prompt": system_prompt,
            "command": f"python3 -c \"Execute task {task_id} as {agent_type}\"",
            "instructions": "Use OpenCode task tool with this system prompt"
        }
    
    def deploy_all_pending(self) -> List[Dict]:
        """Deploy all pending tasks"""
        pending_tasks = self.swarm.list_tasks(status=TaskStatus.PENDING)
        deployments = []
        
        for task in pending_tasks:
            deployment = self.deploy_agent(task.id)
            deployments.append(deployment)
        
        return deployments
    
    def create_execution_script(self) -> str:
        """Create a script that can be used to execute agents"""
        script_content = '''#!/usr/bin/env python3
"""
Agent Execution Script
Called by OpenCode to run an agent on a task
"""

import sys
import json
from pathlib import Path

sys.path.insert(0, '/home/ubuntu/agent-squad')
from persistent_swarm import get_swarm

def execute_task(task_id: str):
    """Execute a single task"""
    swarm = get_swarm()
    executor = AgentExecutor()
    
    deployment = executor.deploy_agent(task_id)
    print(json.dumps(deployment, indent=2))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 execute_agent.py <task_id>")
        sys.exit(1)
    
    execute_task(sys.argv[1])
'''
        
        script_path = Path('/home/ubuntu/agent-squad/execute_agent.py')
        script_path.write_text(script_content)
        script_path.chmod(0o755)
        
        return str(script_path)


def show_deployment_status():
    """Show current deployment status"""
    swarm = get_swarm()
    
    print("🚀 AGENT SWARM DEPLOYMENT STATUS")
    print("=" * 70)
    print()
    
    pending = swarm.list_tasks(status=TaskStatus.PENDING)
    in_progress = swarm.list_tasks(status=TaskStatus.IN_PROGRESS)
    completed = swarm.list_tasks(status=TaskStatus.COMPLETED)
    
    print(f"📋 Task Queue:")
    print(f"   Pending: {len(pending)}")
    print(f"   In Progress: {len(in_progress)}")
    print(f"   Completed: {len(completed)}")
    print()
    
    if pending:
        print("🎯 Ready to Deploy:")
        for task in pending:
            agent_config = swarm.AGENT_TYPES.get(task.agent, {})
            print(f"   • [{task.agent.upper()}] {task.title}")
            print(f"     Task ID: {task.id}")
            print(f"     Agent: {agent_config.get('name', task.agent)}")
            print()
    
    print("=" * 70)
    print("\nTo deploy agents, tell Claude:")
    print("  'Deploy agent on task TASK_ID'")
    print("  'Deploy all pending agents'")
    print("  'Show me what agents are ready'")


if __name__ == "__main__":
    show_deployment_status()
