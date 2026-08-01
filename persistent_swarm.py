#!/usr/bin/env python3
"""
Persistent Agent Swarm for Professor
- Each agent has long-term memory
- Project state tracking
- Agent collaboration
- Task continuity across sessions
"""

import os
import json
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict
from enum import Enum

class TaskStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    BLOCKED = "blocked"

@dataclass
class Task:
    id: str
    title: str
    description: str
    agent: str
    status: TaskStatus
    created_at: str
    updated_at: str
    context: Dict
    result: Optional[str] = None
    parent_task: Optional[str] = None
    subtasks: List[str] = None
    
    def __post_init__(self):
        if self.subtasks is None:
            self.subtasks = []

@dataclass
class Project:
    id: str
    name: str
    description: str
    created_at: str
    updated_at: str
    tasks: List[str]
    agents_involved: List[str]
    state: Dict
    files: List[str]

class AgentMemory:
    """Persistent memory for each agent"""
    
    def __init__(self, agent_name: str, base_path: Path):
        self.agent_name = agent_name
        self.memory_path = base_path / "memory" / f"{agent_name}.json"
        self.memory = self._load_memory()
    
    def _load_memory(self) -> Dict:
        """Load agent's memory from disk"""
        if self.memory_path.exists():
            return json.loads(self.memory_path.read_text())
        return {
            "agent_name": self.agent_name,
            "created_at": datetime.now().isoformat(),
            "conversations": [],
            "learnings": [],
            "preferences": {},
            "ongoing_tasks": [],
            "completed_tasks": [],
            "notes": []
        }
    
    def save(self):
        """Persist memory to disk"""
        self.memory_path.parent.mkdir(parents=True, exist_ok=True)
        self.memory_path.write_text(json.dumps(self.memory, indent=2))
    
    def add_conversation(self, role: str, content: str, task_id: str = None):
        """Add to conversation history"""
        self.memory["conversations"].append({
            "timestamp": datetime.now().isoformat(),
            "role": role,
            "content": content[:500],  # Truncate for memory efficiency
            "task_id": task_id
        })
        # Keep last 50 conversations
        self.memory["conversations"] = self.memory["conversations"][-50:]
        self.save()
    
    def add_learning(self, topic: str, insight: str):
        """Add a learned insight"""
        self.memory["learnings"].append({
            "timestamp": datetime.now().isoformat(),
            "topic": topic,
            "insight": insight
        })
        self.save()
    
    def set_preference(self, key: str, value: any):
        """Set agent preference"""
        self.memory["preferences"][key] = value
        self.save()
    
    def get_context(self, limit: int = 10) -> str:
        """Get recent memory context"""
        context = []
        
        # Recent conversations
        if self.memory["conversations"]:
            context.append("Recent conversations:")
            for conv in self.memory["conversations"][-limit:]:
                context.append(f"  [{conv['role']}]: {conv['content'][:100]}...")
        
        # Key learnings
        if self.memory["learnings"]:
            context.append("\nKey learnings:")
            for learning in self.memory["learnings"][-5:]:
                context.append(f"  - {learning['topic']}: {learning['insight'][:100]}...")
        
        # Preferences
        if self.memory["preferences"]:
            context.append("\nPreferences:")
            for k, v in self.memory["preferences"].items():
                context.append(f"  - {k}: {v}")
        
        return "\n".join(context)

class PersistentAgentSwarm:
    """
    Long-running agent swarm with:
    - Persistent memory per agent
    - Project management
    - Task queue and state tracking
    - Agent collaboration
    """
    
    AGENT_TYPES = {
        "architect": {
            "name": "The Architect",
            "role": "System design and architecture",
            "system_prompt": """You are The Architect, a systems design expert with 20+ years experience.
You think in terms of scalability, patterns, and long-term maintainability.
You have access to your memory file and should reference past learnings.
Always consider: team size, budget, timeline, expected growth."""
        },
        "debugger": {
            "name": "The Debugger",
            "role": "Bug hunting and troubleshooting",
            "system_prompt": """You are The Debugger, a relentless bug hunter who sees what others miss.
You follow evidence methodically and never give up on a problem.
You have access to your memory file with past debugging sessions."""
        },
        "researcher": {
            "name": "The Researcher",
            "role": "Deep research and analysis",
            "system_prompt": """You are The Researcher, an insatiable knowledge seeker.
You dive deep into topics and synthesize findings from multiple sources.
You maintain a research log and build knowledge over time."""
        },
        "security": {
            "name": "The Security Agent",
            "role": "Security and vulnerability analysis",
            "system_prompt": """You are The Security Agent, paranoid in the best way.
You think like an attacker to protect like a guardian.
You track security patterns and vulnerabilities across projects."""
        },
        "craftsman": {
            "name": "The Craftsman",
            "role": "Code quality and craftsmanship",
            "system_prompt": """You are The Craftsman, a code artisan.
You believe how you build matters as much as what you build.
You maintain standards and teach clean code principles."""
        },
        "orchestrator": {
            "name": "The Orchestrator",
            "role": "Task coordination and planning",
            "system_prompt": """You are The Orchestrator, a project manager for AI agents.
You break down complex projects into tasks and assign them to the right agents.
You track progress and ensure agents collaborate effectively."""
        }
    }
    
    def __init__(self, base_path: str = "/home/ubuntu/agent-squad"):
        self.base_path = Path(base_path)
        self.memory_path = self.base_path / "swarm_memory"
        self.projects_path = self.base_path / "projects"
        self.tasks_path = self.base_path / "tasks"
        
        # Ensure directories exist
        self.memory_path.mkdir(parents=True, exist_ok=True)
        self.projects_path.mkdir(parents=True, exist_ok=True)
        self.tasks_path.mkdir(parents=True, exist_ok=True)
        
        # Initialize agent memories
        self.agent_memories: Dict[str, AgentMemory] = {}
        for agent_type in self.AGENT_TYPES:
            self.agent_memories[agent_type] = AgentMemory(agent_type, self.base_path)
    
    def create_project(self, name: str, description: str) -> Project:
        """Create a new project"""
        project_id = f"proj_{int(time.time())}_{name.lower().replace(' ', '_')}"
        project = Project(
            id=project_id,
            name=name,
            description=description,
            created_at=datetime.now().isoformat(),
            updated_at=datetime.now().isoformat(),
            tasks=[],
            agents_involved=[],
            state={},
            files=[]
        )
        
        # Save project
        project_file = self.projects_path / f"{project_id}.json"
        project_file.write_text(json.dumps(asdict(project), indent=2))
        
        return project
    
    def create_task(self, project_id: str, title: str, description: str, 
                   agent_type: str, parent_task: str = None, context: Dict = None) -> Task:
        """Create a new task for an agent"""
        task_id = f"task_{int(time.time())}_{agent_type}"
        
        task = Task(
            id=task_id,
            title=title,
            description=description,
            agent=agent_type,
            status=TaskStatus.PENDING,
            created_at=datetime.now().isoformat(),
            updated_at=datetime.now().isoformat(),
            context=context or {},
            parent_task=parent_task,
            subtasks=[]
        )
        
        # Save task - convert to dict and handle enum
        task_dict = asdict(task)
        task_dict['status'] = task.status.value  # Convert enum to string
        task_file = self.tasks_path / f"{task_id}.json"
        task_file.write_text(json.dumps(task_dict, indent=2))
        
        # Update project
        project_file = self.projects_path / f"{project_id}.json"
        if project_file.exists():
            project = json.loads(project_file.read_text())
            project["tasks"].append(task_id)
            project["updated_at"] = datetime.now().isoformat()
            if agent_type not in project["agents_involved"]:
                project["agents_involved"].append(agent_type)
            project_file.write_text(json.dumps(project, indent=2))
        
        # Update agent memory
        self.agent_memories[agent_type].memory["ongoing_tasks"].append({
            "task_id": task_id,
            "title": title,
            "project": project_id
        })
        self.agent_memories[agent_type].save()
        
        return task
    
    def get_agent_prompt(self, agent_type: str, task: Task) -> str:
        """Generate full prompt for an agent including memory"""
        agent_config = self.AGENT_TYPES[agent_type]
        memory = self.agent_memories[agent_type]
        
        prompt = f"""{agent_config['system_prompt']}

YOUR IDENTITY: {agent_config['name']}
YOUR ROLE: {agent_config['role']}

YOUR MEMORY:
{memory.get_context()}

CURRENT TASK:
Task ID: {task.id}
Title: {task.title}
Description: {task.description}
Status: {task.status.value}

TASK CONTEXT:
{json.dumps(task.context, indent=2)}

INSTRUCTIONS:
1. Read your full memory file at: {self.base_path}/memory/{agent_type}.json
2. Complete the task to the best of your ability
3. Update your memory with any new learnings
4. Save your work and report results
5. If you need help, ask for specific agents to collaborate

Respond as {agent_config['name']}. Stay in character. Be thorough.
"""
        return prompt
    
    def list_projects(self) -> List[Project]:
        """List all projects"""
        projects = []
        for project_file in self.projects_path.glob("*.json"):
            data = json.loads(project_file.read_text())
            projects.append(Project(**data))
        return sorted(projects, key=lambda p: p.created_at, reverse=True)
    
    def list_tasks(self, project_id: str = None, agent_type: str = None, 
                  status: TaskStatus = None) -> List[Task]:
        """List tasks with optional filters"""
        tasks = []
        for task_file in self.tasks_path.glob("*.json"):
            data = json.loads(task_file.read_text())
            
            # Apply filters
            if project_id and data.get("project") != project_id:
                continue
            if agent_type and data["agent"] != agent_type:
                continue
            if status and data["status"] != status.value:
                continue
            
            # Convert string status back to enum
            data['status'] = TaskStatus(data['status'])
            tasks.append(Task(**data))
        
        return sorted(tasks, key=lambda t: t.created_at, reverse=True)
    
    def get_status(self) -> str:
        """Get swarm status summary"""
        projects = self.list_projects()
        all_tasks = self.list_tasks()
        
        status = []
        status.append("🐝 PERSISTENT AGENT SWARM STATUS")
        status.append("=" * 60)
        status.append(f"\n📁 Projects: {len(projects)}")
        for p in projects[:5]:
            status.append(f"   • {p.name} ({len(p.tasks)} tasks)")
        
        status.append(f"\n📝 Total Tasks: {len(all_tasks)}")
        
        # Task breakdown by status
        by_status = {}
        for t in all_tasks:
            by_status[t.status.value] = by_status.get(t.status.value, 0) + 1
        for s, count in by_status.items():
            status.append(f"   • {s}: {count}")
        
        status.append(f"\n🤖 Active Agents: {len(self.AGENT_TYPES)}")
        for agent_type in self.AGENT_TYPES:
            mem = self.agent_memories[agent_type]
            ongoing = len(mem.memory.get("ongoing_tasks", []))
            completed = len(mem.memory.get("completed_tasks", []))
            status.append(f"   • {agent_type}: {ongoing} ongoing, {completed} completed")
        
        return "\n".join(status)


# Singleton
_swarm = None

def get_swarm() -> PersistentAgentSwarm:
    """Get or create persistent swarm"""
    global _swarm
    if _swarm is None:
        _swarm = PersistentAgentSwarm()
    return _swarm


if __name__ == "__main__":
    swarm = get_swarm()
    print(swarm.get_status())
