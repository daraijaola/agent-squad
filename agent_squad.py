#!/usr/bin/env python3
"""
Agent Squad - Multi-Agent System for Professor
Coordinates 5 specialized agents 

MODE 1: Direct Bedrock API calls (requires AWS credentials)
MODE 2: Through Claude (agents use Claude's reasoning with their personas)
"""

import os
import sys
import json
import asyncio
from datetime import datetime
from typing import List, Dict, Optional
from dataclasses import dataclass
from pathlib import Path

@dataclass
class AgentConfig:
    name: str
    persona_file: str
    description: str
    specialty: str

AGENTS = {
    "architect": AgentConfig(
        name="The Architect",
        persona_file="config/architect.md",
        description="System design and architecture specialist",
        specialty="architecture, scalability, system design"
    ),
    "debugger": AgentConfig(
        name="The Debugger",
        persona_file="config/debugger.md",
        description="Bug hunting and troubleshooting specialist",
        specialty="debugging, error analysis, root cause"
    ),
    "researcher": AgentConfig(
        name="The Researcher",
        persona_file="config/researcher.md",
        description="Deep web research and analysis specialist",
        specialty="research, documentation, tech evaluation"
    ),
    "security": AgentConfig(
        name="The Security Agent",
        persona_file="config/security.md",
        description="Security and vulnerability specialist",
        specialty="security, vulnerabilities, best practices"
    ),
    "craftsman": AgentConfig(
        name="The Craftsman",
        persona_file="config/craftsman.md",
        description="Code quality and craftsmanship specialist",
        specialty="clean code, testing, refactoring"
    )
}


class Agent:
    """Individual agent with specialized persona"""
    
    def __init__(self, config: AgentConfig):
        self.config = config
        self.persona = self._load_persona()
        self.conversation_history = []
    
    def _load_persona(self) -> str:
        """Load agent persona from file"""
        base_path = Path(__file__).parent
        persona_path = base_path / self.config.persona_file
        if persona_path.exists():
            return persona_path.read_text()
        return f"You are {self.config.name}, {self.config.description}."
    
    def get_prompt_for_task(self, task: str, context: str = "") -> str:
        """Generate the full prompt for this agent"""
        prompt = f"{self.persona}\n\n"
        prompt += "=" * 60 + "\n"
        prompt += "TASK FOR YOU:\n"
        prompt += "=" * 60 + "\n\n"
        
        if context:
            prompt += f"Context:\n{context}\n\n"
        
        prompt += f"Task: {task}\n\n"
        prompt += f"Respond as {self.config.name}. Stay in character."
        
        return prompt
    
    async def think(self, task: str, context: str = "") -> str:
        """
        Execute agent's specialty on a task
        
        When called from Claude: Claude will use this prompt with his own reasoning
        When called directly: Requires Bedrock API integration
        """
        prompt = self.get_prompt_for_task(task, context)
        
        # Store in history
        self.conversation_history.append({
            "timestamp": datetime.now().isoformat(),
            "task": task,
            "context": context,
            "full_prompt": prompt
        })
        
        return prompt


class AgentSquad:
    """Coordinator for all agents"""
    
    def __init__(self):
        self.agents: Dict[str, Agent] = {
            name: Agent(config)
            for name, config in AGENTS.items()
        }
    
    async def deploy(self, agent_names: List[str], task: str, context: str = "") -> Dict[str, str]:
        """Deploy specific agents to work on a task - returns prompts for Claude"""
        results = {}
        
        # Validate agent names
        for name in agent_names:
            if name not in self.agents:
                raise ValueError(f"Unknown agent: {name}. Available: {list(self.agents.keys())}")
        
        # Generate prompts for each agent
        for name in agent_names:
            prompt = await self.agents[name].think(task, context)
            results[name] = prompt
        
        return results
    
    async def deploy_all(self, task: str, context: str = "") -> Dict[str, str]:
        """Deploy all agents on a task"""
        return await self.deploy(list(self.agents.keys()), task, context)
    
    def get_agent_info(self) -> str:
        """Get information about available agents"""
        info = "Available Agents:\n"
        for name, config in AGENTS.items():
            info += f"\n  {name}: {config.description}"
            info += f"\n    Specialty: {config.specialty}"
        return info
    
    def list_agents(self) -> List[str]:
        """List available agent names"""
        return list(self.agents.keys())


# Singleton instance
_squad = None

def get_squad() -> AgentSquad:
    """Get or create agent squad singleton"""
    global _squad
    if _squad is None:
        _squad = AgentSquad()
    return _squad


# CLI interface
async def main():
    """CLI entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Agent Squad - Deploy specialized agents")
    parser.add_argument("--agent", "-a", nargs="+", help="Agent(s) to deploy")
    parser.add_argument("--task", "-t", required=True, help="Task description")
    parser.add_argument("--context", "-c", help="Additional context")
    parser.add_argument("--list", "-l", action="store_true", help="List available agents")
    parser.add_argument("--prompt", "-p", action="store_true", help="Output prompts for Claude")
    
    args = parser.parse_args()
    
    squad = get_squad()
    
    if args.list:
        print(squad.get_agent_info())
        return
    
    if not args.agent:
        print("Error: Specify at least one agent with --agent")
        print(squad.get_agent_info())
        sys.exit(1)
    
    print(f"Deploying agents: {', '.join(args.agent)}")
    print(f"Task: {args.task}\n")
    print("=" * 60)
    
    results = await squad.deploy(args.agent, args.task, args.context or "")
    
    if args.prompt:
        # Output prompts that can be given to Claude
        for name, prompt in results.items():
            print(f"\n{'='*60}")
            print(f"PROMPT FOR {AGENTS[name].name.upper()}")
            print(f"{'='*60}\n")
            print(prompt)
            print(f"\n{'='*60}\n")
    else:
        print("\nTo use these agents, provide the prompts to Claude.")
        print("Or run with --prompt flag to see the full prompts.\n")
        for name in results:
            print(f"  - {name}: Ready")


if __name__ == "__main__":
    asyncio.run(main())
