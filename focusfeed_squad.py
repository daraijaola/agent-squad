#!/usr/bin/env python3
"""
FocusFeed Agent Squad
Custom Swarms implementation using Kimi K2.5 via Bedrock Mantle
"""

import os
import sys
from pathlib import Path

# Load configuration
sys.path.insert(0, '/home/ubuntu/agent-squad')
import swarms_config

from swarms import Agent, SequentialWorkflow, HierarchicalSwarm
from bedrock_mantle_llm import BedrockMantleLLM

# Load agent personalities from config files
def load_persona(agent_name: str) -> str:
    """Load agent personality from config file"""
    persona_path = Path(f'/home/ubuntu/agent-squad/config/{agent_name}.md')
    if persona_path.exists():
        return persona_path.read_text()
    return f"You are the {agent_name} agent."

# Create our 5 specialized agents using Swarms + Kimi K2.5
class FocusFeedSquad:
    """Custom agent squad for FocusFeed project"""
    
    def __init__(self):
        self.llm = BedrockMantleLLM()  # Custom LLM wrapper
        self.agents = self._create_agents()
    
    def _create_agents(self):
        """Create all 5 agents with their personalities"""
        
        # The Architect - System design specialist
        architect = Agent(
            agent_name="The-Architect",
            agent_description="System design and architecture specialist with 20+ years experience",
            system_prompt=load_persona("architect"),
            llm=self.llm,  # Use custom LLM
            max_loops=3,
            autosave=True,
            verbose=True,
            saved_state_path="/home/ubuntu/agent-squad/memory/architect.json"
        )
        
        # The Debugger - Bug hunting specialist  
        debugger = Agent(
            agent_name="The-Debugger",
            agent_description="Bug hunting and troubleshooting specialist",
            system_prompt=load_persona("debugger"),
            llm=self.llm,
            max_loops=3,
            autosave=True,
            verbose=True,
            saved_state_path="/home/ubuntu/agent-squad/memory/debugger.json"
        )
        
        # The Researcher - Deep research specialist
        researcher = Agent(
            agent_name="The-Researcher", 
            agent_description="Deep web research and analysis specialist",
            system_prompt=load_persona("researcher"),
            llm=self.llm,
            max_loops=3,
            autosave=True,
            verbose=True,
            saved_state_path="/home/ubuntu/agent-squad/memory/researcher.json"
        )
        
        # The Security Agent - Security specialist
        security = Agent(
            agent_name="The-Security-Agent",
            agent_description="Security and vulnerability detection specialist", 
            system_prompt=load_persona("security"),
            llm=self.llm,
            max_loops=3,
            autosave=True,
            verbose=True,
            saved_state_path="/home/ubuntu/agent-squad/memory/security.json"
        )
        
        # The Craftsman - Code quality specialist
        craftsman = Agent(
            agent_name="The-Craftsman",
            agent_description="Code quality and craftsmanship specialist",
            system_prompt=load_persona("craftsman"),
            llm=self.llm,
            max_loops=3,
            autosave=True,
            verbose=True,
            saved_state_path="/home/ubuntu/agent-squad/memory/craftsman.json"
        )
        
        return {
            "architect": architect,
            "debugger": debugger,
            "researcher": researcher,
            "security": security,
            "craftsman": craftsman
        }
    
    def deploy_single(self, agent_name: str, task: str):
        """Deploy a single agent on a task"""
        if agent_name not in self.agents:
            raise ValueError(f"Unknown agent: {agent_name}")
        
        print(f"🚀 Deploying {agent_name}...")
        agent = self.agents[agent_name]
        result = agent.run(task)
        return result
    
    def deploy_sequential(self, agent_names: list, initial_task: str):
        """Deploy agents in sequence (output of one → input of next)"""
        agents = [self.agents[name] for name in agent_names if name in self.agents]
        
        workflow = SequentialWorkflow(agents=agents)
        result = workflow.run(initial_task)
        return result
    
    def deploy_hierarchical(self, director_task: str):
        """Deploy hierarchical swarm with director coordinating workers"""
        workers = list(self.agents.values())
        
        swarm = HierarchicalSwarm(
            name="FocusFeed-Dev-Team",
            description="Multi-agent team for FocusFeed development",
            agents=workers,
            max_loops=2,
            verbose=True
        )
        
        result = swarm.run(director_task)
        return result
    
    def get_status(self):
        """Get squad status"""
        return {
            "agents": list(self.agents.keys()),
            "model": "moonshotai.kimi-k2.5 (Bedrock Mantle)",
            "status": "Ready for deployment"
        }


if __name__ == "__main__":
    # Test the squad
    squad = FocusFeedSquad()
    status = squad.get_status()
    
    print("🐝 FOCUSFEED AGENT SQUAD")
    print("=" * 60)
    print(f"Model: {status['model']}")
    print(f"Agents: {', '.join(status['agents'])}")
    print(f"Status: {status['status']}")
    print()
    print("Ready to deploy on FocusFeed project!")
    print()
    print("Usage:")
    print("  squad.deploy_single('researcher', 'Research X API limits')")
    print("  squad.deploy_sequential(['architect', 'security'], 'Design system')")
    print("  squad.deploy_hierarchical('Build X automation system')")

