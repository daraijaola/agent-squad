#!/usr/bin/env python3
"""
Redeploy Architect with explicit file write instructions
"""

from focusfeed_squad import FocusFeedSquad
from datetime import datetime
import os

print('🏗️  REDEPLOYING THE ARCHITECT - WITH FILE WRITE INSTRUCTIONS')
print('='*70)
print(f'Started at: {datetime.now()}')
print('This time with explicit SAVE TO DISK instructions')
print()

squad = FocusFeedSquad()

architect_task = """
DESIGN THE COMPLETE FOCUSFEED SYSTEM ARCHITECTURE AND SAVE TO DISK

You are The Architect. Design a production-ready system architecture for FocusFeed.

BASED ON PREVIOUS RESEARCH:
- X automation requires browser automation (Playwright) with sophisticated stealth
- Dwell time is the #1 algorithm signal (15-45 seconds per content)
- Safe limits: 50-100 likes/day, 20-30 follows/day
- Fingerprint consistency per account (not randomization)
- Circadian rhythm timing (sleep 8 hours)
- Hybrid approach: API for reading (limited), Browser for engagement

CRITICAL INSTRUCTION: YOU MUST SAVE YOUR COMPLETE DESIGN TO A FILE

=== WRITE THE FILE ===

Use the write_to_file tool to save your complete architecture to:
/home/ubuntu/agent-squad/design/focusfeed_architecture.md

The file MUST include:

1. **Executive Summary** - High-level overview, key decisions

2. **System Architecture Diagram** - ASCII art showing all components and data flow

3. **Component Breakdown:**
   - Frontend (React web dashboard)
   - Backend API (FastAPI)
   - Database layer (PostgreSQL + Redis)
   - Automation engine (Playwright workers)
   - Proxy management
   - Monitoring/alerting

4. **Database Schema** - Complete SQL for all tables

5. **Automation Worker Design:**
   - State machine for each account
   - The dwell time simulator (CRITICAL COMPONENT)
   - Engagement decision tree
   - Circadian rhythm engine
   - Rate limiting enforcement

6. **Stealth Subsystem:**
   - Fingerprint generation and storage
   - Proxy rotation logic
   - Mouse movement implementation
   - Scroll pattern generation
   - Timing/circadian rhythm engine
   - Session persistence

7. **Safety & Monitoring:**
   - Shadowban detection methods
   - Rate limit handling
   - CAPTCHA detection
   - Account health scoring
   - Automatic pause/resume

8. **API Specification** - All REST endpoints

9. **Deployment Architecture:**
   - Docker Compose setup
   - Environment variables
   - Secrets management

10. **Implementation Phases** - What to build first, second, third

11. **Technology Stack Summary** - Final choices with versions

=== CODE SNIPPETS ===

Include actual Python code for:
- The DwellTimeSimulator class
- The EngagementEngine class
- The StealthManager class
- Database models (SQLAlchemy)
- FastAPI routes

=== FINAL CHECK ===

Before finishing, verify:
1. The file /home/ubuntu/agent-squad/design/focusfeed_architecture.md exists
2. It contains all 11 sections above
3. Code snippets are syntactically correct

Take your time. Think deeply. Make it comprehensive.
"""

print('Deploying The Architect...')
print('Task: Complete System Architecture Design + SAVE TO DISK')
print()

result = squad.deploy_single('architect', architect_task)

print()
print('='*70)
print('ARCHITECT COMPLETE')
print('='*70)
print()

# Check if file was created
if os.path.exists('/home/ubuntu/agent-squad/design/focusfeed_architecture.md'):
    size = os.path.getsize('/home/ubuntu/agent-squad/design/focusfeed_architecture.md')
    print(f'✅ SUCCESS: Architecture file created')
    print(f'   Location: /home/ubuntu/agent-squad/design/focusfeed_architecture.md')
    print(f'   Size: {size:,} bytes')
else:
    print('❌ WARNING: Architecture file was not created')
    print('The agent may have completed without writing to disk.')
