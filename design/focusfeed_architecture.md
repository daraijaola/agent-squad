# FocusFeed System Architecture

> **Version:** 1.0.0  
> **Date:** 2026-08-02  
> **Architect:** The Architect  
> **Status:** Production-Ready Design

---

## 1. Executive Summary

Let's step back and look at the bigger picture...

FocusFeed is an intelligent content aggregation and engagement automation platform designed to help users curate, consume, and thoughtfully engage with social media content—specifically X (formerly Twitter). The system operates at the intersection of human-like behavior simulation and responsible automation.

### Key Architectural Decisions

| Decision | Rationale |
|----------|-----------|
| **Hybrid API + Browser** | API for read operations (efficiency), Browser for engagement (authenticity) |
| **Stateful Worker Architecture** | Each account maintains persistent state, fingerprint, and behavioral patterns |
| **Circadian Rhythm Engine** | Human-like sleep/wake cycles prevent detection patterns |
| **Dwell Time Simulation** | The #1 algorithm signal; 15-45s per content with realistic variance |
| **Fingerprint Consistency** | Per-account persistent identity, not randomization (which triggers detection) |
| **Conservative Rate Limits** | 50-100 likes/day, 20-30 follows/day—well under platform thresholds |

### Core Philosophy
The system is designed around **authentic engagement simulation**, not spam. Every action mimics genuine user behavior with appropriate delays, reading patterns, and organic timing. This isn't about gaming the system—it's about thoughtful automation that respects platform ecosystems.

---

## 2. System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              CLIENT LAYER                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐          │
│  │  React Web App  │    │  Chrome Ext     │    │  Mobile (PWA)   │          │
│  │  (Dashboard)    │    │  (Content Injector)│   │  (Future)       │          │
│  │                 │    │                 │    │                 │          │
│  └────────┬────────┘    └────────┬────────┘    └─────────────────┘          │
│           │                      │                                           │
│           │                      │                                           │
│           ▼                      ▼                                           │
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────────┐ │
│  │                         API GATEWAY (Nginx)                             │ │
│  │                    Rate Limiting | SSL | Load Balancing                   │ │
│  └─────────────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────┘
                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                           APPLICATION LAYER                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────────┐ │
│  │                     FASTAPI BACKEND SERVICE                             │ │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │ │
│  │  │   Auth       │  │   Content    │  │   Engagement │  │   Account    │ │ │
│  │  │   Module     │  │   Module     │  │   Module     │  │   Module     │ │ │
│  │  └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘ │ │
│  │             ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │ │
│  │             │   Queue      │  │   Feed       │  │  Analytics   │         │ │
│  │             │   Module     │  │   Module     │  │   Module     │         │ │
│  │             └──────────────┘  └──────────────┘  └──────────────┘         │ │
│  └─────────────────────────────────────────────────────────────────────────┘ │
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────────┐ │
│  │                      REDIS LAYER (Celery Broker + Cache)                │ │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐         │ │
│  │  │  Task Queue     │  │  Session Cache  │  │  Rate Limit     │         │ │
│  │  │  (Celery)       │  │  (TTL: 24h)     │  │  Store          │         │ │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────┘         │ │
│  └─────────────────────────────────────────────────────────────────────────┘ │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
                                          │
                    ┌─────────────────────┼─────────────────────┐
                    │                     │                     │
                    ▼                     ▼                     ▼
┌───────────────────────┐  ┌───────────────────────┐  ┌───────────────────────┐
│   AUTOMATION LAYER    │  │    DATA LAYER         │  │   MONITORING LAYER    │
├───────────────────────┤  ├───────────────────────┤  ├───────────────────────┤
│                       │  │                       │  │                       │
│  ┌─────────────────┐  │  │  ┌───────────────┐    │  │  ┌───────────────┐    │
│  │ Celery Workers  │  │  │  │  PostgreSQL   │    │  │  │  Prometheus   │    │
│  │ (Orchestrator)  │──┼──┤  │  ┌─────────┐  │    │  │  │  + Grafana    │    │
│  └─────────────────┘  │  │  │  │  Users  │  │    │  │  └───────────────┘    │
│          │            │  │  │  │  Accounts│  │    │  │                       │
│          ▼            │  │  │  │  Content │  │    │  │  ┌───────────────┐    │
│  ┌─────────────────┐  │  │  │  │  Engagements│   │    │  │  │   Sentry      │    │
│  │  Worker Pool    │  │  │  │  │  Sessions│  │    │  │  │  (Error       │    │
│  │ ┌─────┐┌─────┐ │  │  │  │  └─────────┘  │    │  │  │   Tracking)   │    │
│  │ │ W1  ││ W2  │ │  │  │  │  ┌───────────────┐  │  │  └───────────────┘    │
│  │ │(P*) ││(P*) │ │  │  │  │  │    MinIO      │  │  │                       │
│  │ └─────┘└─────┘ │  │  │  │  │  (Screenshots │  │  │  ┌───────────────┐    │
│  │ ┌─────┐┌─────┐ │  │  │  │  │   & Assets)   │  │  │  │   Health      │    │
│  │ │ W3  ││ W4  │  │  │  │  └───────────────┘  │  │  │  │   Checks      │    │
│  │ │(P*) ││(P*) │ │  │  │  │                     │  │  │  │   (Internal)  │    │
│  │ └─────┘└─────┘ │  │  │  │                     │  │  │  └───────────────┘    │
│  └─────────────────┘  │  │  │                     │  │  │                       │
│  *Playwright browser  │  │  │                     │  │  │                       │
│                       │  │  │                     │  │  │                       │
└───────────────────────┘  │  │                     │  │  │                       │
                           │  │                     │  │  │                       │
└───────────────────────┘  └───────────────────────┘  └───────────────────────┘
                    │
                    │
                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         EXTERNAL SERVICES                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐          │
│  │  X Platform │  │  Proxy      │  │  CAPTCHA    │  │  Email/SMS  │          │
│  │  (Target)   │  │  Provider   │  │  Solver     │  │  (Alerts)   │          │
│  │             │  │  (BrightData│  │  (2captcha) │  │             │          │
│  │  - API      │  │  /IPRoyal)  │  │             │  │             │          │
│  │  - Browser  │  │             │  │             │  │             │          │
│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘          │
│                                                                              │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘

Legend:
  W1-W4 = Worker instances
  P*    = Playwright browser instance per worker
  API   = X API v2 (limited operations)
  Browser = Full Chrome/Edge via Playwright
```

### Data Flow Overview

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                           ENGAGEMENT FLOW                                    │
└──────────────────────────────────────────────────────────────────────────────┘

User Configures Feed ──► System Fetches Content ──► Dwell Time Simulator
                                                            │
                                                            ▼
                                                  ┌─────────────────┐
                                                  │  Scroll & Read  │
                                                  │  (15-45s/content)│
                                                  └────────┬────────┘
                                                           │
                    ┌────────────────────────────┼────────────────────────────┐
                    │                            │                            │
                    ▼                            ▼                            ▼
            ┌─────────┐                 ┌─────────┐                 ┌─────────┐
            │  Like   │                 │  Repost │                 │ Skip    │
            │ (decide)│                 │ (rare)  │                 │ (most)  │
            └────┬────┘                 └────┬────┘                 └────┬────┘
                 │                           │                           │
                 ▼                           ▼                           ▼
            ┌─────────┐                 ┌─────────┐                 ┌─────────┐
            │ Execute │                 │ Execute │                 │ Mark as │
            │ w/delay │                 │ w/delay │                 │ viewed  │
            │ & mouse │                 │ & mouse │                 │         │
            │ movement│                 │ movement│                 │         │
            └────┬────┘                 └────┬────┘                 └────┬────┘
                 │                           │                           │
                 └───────────────────────────┼───────────────────────────┘
                                             │
                                             ▼
                                    ┌─────────────────┐
                                    │  Update Metrics │
                                    │  & Health Score │
                                    └─────────────────┘
```

---

## 3. Component Breakdown

### 3.1 Frontend (React Web Dashboard)

```typescript
// Architecture: React 18 + TypeScript + TanStack Query + Tailwind

Key Features:
├── Dashboard Overview
│   ├── Account health scores
│   ├── Daily engagement stats
│   └── Queue status
├── Feed Configuration
│   ├── Topic selection
│   ├── Keyword filters
│   └── Engagement rules
├── Account Management
│   ├── Credential storage (encrypted)
│   ├── Fingerprint viewer
│   └── Proxy assignment
├── Content Queue
│   ├── Pending items
│   ├── Processing status
│   └── History
└── Analytics
    ├── Engagement rates
    ├── Dwell time averages
    └── Detection events

State Management:
- Zustand for global state
- TanStack Query for server state
- React Hook Form for forms

Key Components:
1. HealthScoreCard - Visual account status
2. EngagementChart - Daily activity visualization
3. FeedConfigurator - Topic/rule management
4. QueueMonitor - Real-time processing view
5. StealthStatus - Fingerprint & proxy health
```

### 3.2 Backend API (FastAPI)

```python
# Core modules structure
focusfeed/
├── api/
│   ├── v1/
│   │   ├── __init__.py
│   │   ├── auth.py          # JWT authentication
│   │   ├── accounts.py      # Account CRUD + status
│   │   ├── feeds.py         # Feed configuration
│   │   ├── content.py       # Content queue management
│   │   ├── engagement.py    # Engagement rules
│   │   ├── analytics.py     # Stats and reporting
│   │   └── health.py        # System health checks
│   └── deps.py              # Dependencies (DB, auth)
├── core/
│   ├── config.py            # Settings management
│   ├── security.py          # Password hashing, JWT
│   └── logging.py           # Structured logging
├── services/
│   ├── account_service.py
│   ├── feed_service.py
│   ├── content_service.py
│   └── analytics_service.py
└── main.py                  # Application entry
```

### 3.3 Database Layer

**PostgreSQL** - Primary datastore for relational data
**Redis** - Task queue, session cache, rate limiting

### 3.4 Automation Engine (Playwright Workers)

```python
# Worker architecture
class AutomationWorker:
    """
    Each worker manages 1-5 accounts with isolated browser contexts.
    Workers are the heart of the stealth system.
    """
    
    Components:
    ├── BrowserManager
    │   ├── Persistent context per account
    │   ├── Fingerprint injection
    │   └── Proxy routing
    ├── DwellTimeSimulator
    │   ├── Content consumption simulation
    │   ├── Scroll pattern generation
    │   └── Reading time calculation
    ├── EngagementEngine
    │   ├── Decision tree evaluation
    │   ├── Action execution
    │   └── Post-action validation
    ├── StealthManager
    │   ├── Mouse movement curves
    │   ├── Timing jitter
    │   └── Detection avoidance
    └── HealthMonitor
        ├── Rate limit tracking
        ├── Shadowban detection
        └── Automatic throttling
```

### 3.5 Proxy Management

```
Proxy Architecture:

┌─────────────────────────────────────────┐
│              Proxy Pool Manager         │
├─────────────────────────────────────────┤
│                                         │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐ │
│  │ Static  │  │ Rotating│  │ Mobile  │ │
│  │ Residential│  │ Datacenter│  │ 4G/5G   │ │
│  │ (Primary)│  │ (Backup) │  │ (Premium)│ │
│  └────┬────┘  └────┬────┘  └────┬────┘ │
│       │            │            │       │
│       └────────────┼────────────┘       │
│                    │                    │
│                    ▼                    │
│           ┌─────────────┐               │
│           │  Assignment │               │
│           │  Logic      │               │
│           └──────┬──────┘               │
│                  │                      │
│        ┌─────────┼─────────┐             │
│        │         │         │             │
│        ▼         ▼         ▼             │
│    ┌───────┐ ┌───────┐ ┌───────┐       │
│    │Acct A │ │Acct B │ │Acct C │       │
│    │Proxy 1│ │Proxy 2│ │Proxy 3│       │
│    └───────┘ └───────┘ └───────┘       │
│                                         │
└─────────────────────────────────────────┘

Rules:
- 1 proxy per account (sticky assignment)
- Geographic matching (account timezone)
- Health checking every 5 minutes
- Automatic failover on failure
- No proxy reuse within 24h for failed accounts
```

### 3.6 Monitoring & Alerting

```
Monitoring Stack:

┌─────────────────────────────────────────┐
│           Metrics Collection            │
├─────────────────────────────────────────┤
│                                         │
│  Application Metrics (Prometheus)       │
│  ├── engagement_operations_total        │
│  ├── engagement_duration_seconds        │
│  ├── account_health_score               │
│  ├── dwell_time_seconds                 │
│  ├── proxy_response_time_ms             │
│  └── detection_events_total             │
│                                         │
│  System Metrics                         │
│  ├── worker_cpu_usage                   │
│  ├── browser_memory_mb                  │
│  ├── queue_depth                        │
│  └── task_processing_rate               │
│                                         │
└─────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────┐
│           Alerting Rules                │
├─────────────────────────────────────────┤
│                                         │
│  Critical (PagerDuty/SMS)               │
│  ├── Account shadowbanned               │
│  ├── CAPTCHA loop detected              │
│  ├── Proxy pool exhausted               │
│  └── Database connection failure        │
│                                         │
│  Warning (Email/Slack)                  │
│  ├── Engagement rate drop > 30%         │
│  ├── Dwell time below threshold         │
│  └── Health score declining             │
│                                         │
│  Info (Dashboard)                       │
│  ├── Daily summary                      │
│  ├── New content discovered             │
│  └── Successful engagements             │
│                                         │
└─────────────────────────────────────────┘
```

---

## 4. Database Schema

```sql
-- ============================================
-- FocusFeed Database Schema
-- PostgreSQL 15+
-- ============================================

-- Enable required extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- ============================================
-- USERS & AUTHENTICATION
-- ============================================

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    full_name VARCHAR(255),
    is_active BOOLEAN DEFAULT TRUE,
    is_superuser BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    last_login TIMESTAMP WITH TIME ZONE
);

CREATE INDEX idx_users_email ON users(email);

-- ============================================
-- ACCOUNTS (X/Twitter Accounts)
-- ============================================

CREATE TABLE accounts (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    
    -- Platform credentials (encrypted at application layer)
    platform VARCHAR(50) DEFAULT 'x',
    username VARCHAR(255) NOT NULL,
    encrypted_password TEXT NOT NULL,
    encrypted_api_key TEXT,
    encrypted_api_secret TEXT,
    encrypted_access_token TEXT,
    encrypted_access_token_secret TEXT,
    
    -- Account status
    status VARCHAR(50) DEFAULT 'active', -- active, paused, suspended, shadowbanned
    health_score INTEGER DEFAULT 100, -- 0-100
    
    -- Behavioral configuration
    timezone VARCHAR(50) DEFAULT 'America/New_York',
    daily_like_limit INTEGER DEFAULT 75,
    daily_follow_limit INTEGER DEFAULT 25,
    daily_repost_limit INTEGER DEFAULT 10,
    
    -- Circadian rhythm
    wake_time TIME DEFAULT '08:00',
    sleep_time TIME DEFAULT '00:00',
    active_days INTEGER[] DEFAULT ARRAY[1,2,3,4,5,6,7], -- ISO days
    
    -- Engagement preferences
    min_dwell_time_seconds INTEGER DEFAULT 15,
    max_dwell_time_seconds INTEGER DEFAULT 45,
    like_probability DECIMAL(3,2) DEFAULT 0.15, -- 15% of content
    follow_probability DECIMAL(3,2) DEFAULT 0.05,
    repost_probability DECIMAL(3,2) DEFAULT 0.02,
    
    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    last_engagement_at TIMESTAMP WITH TIME ZONE,
    last_health_check_at TIMESTAMP WITH TIME ZONE,
    
    UNIQUE(user_id, username)
);

CREATE INDEX idx_accounts_user_id ON accounts(user_id);
CREATE INDEX idx_accounts_status ON accounts(status);
CREATE INDEX idx_accounts_health ON accounts(health_score);

-- ============================================
-- PROXIES
-- ============================================

CREATE TABLE proxies (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    
    -- Provider info
    provider VARCHAR(100) NOT NULL, -- brightdata, iproyal, etc.
    proxy_type VARCHAR(50) NOT NULL, -- residential, datacenter, mobile
    
    -- Connection details (encrypted)
    encrypted_host TEXT NOT NULL,
    encrypted_port TEXT NOT NULL,
    encrypted_username TEXT,
    encrypted_password TEXT,
    
    -- Geographic info
    country_code CHAR(2),
    region VARCHAR(100),
    city VARCHAR(100),
    
    -- Status
    is_active BOOLEAN DEFAULT TRUE,
    is_assigned BOOLEAN DEFAULT FALSE,
    assigned_account_id UUID REFERENCES accounts(id) ON DELETE SET NULL,
    assigned_at TIMESTAMP WITH TIME ZONE,
    
    -- Health metrics
    success_count INTEGER DEFAULT 0,
    failure_count INTEGER DEFAULT 0,
    last_used_at TIMESTAMP WITH TIME ZONE,
    last_failed_at TIMESTAMP WITH TIME ZONE,
    average_response_ms INTEGER,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_proxies_assigned ON proxies(assigned_account_id);
CREATE INDEX idx_proxies_active ON proxies(is_active) WHERE is_active = TRUE;
CREATE INDEX idx_proxies_geography ON proxies(country_code, region);

-- ============================================
-- BROWSER FINGERPRINTS
-- ============================================

CREATE TABLE fingerprints (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    account_id UUID NOT NULL UNIQUE REFERENCES accounts(id) ON DELETE CASCADE,
    
    -- User Agent (consistent per account)
    user_agent TEXT NOT NULL,
    
    -- Viewport (consistent per account)
    viewport_width INTEGER NOT NULL,
    viewport_height INTEGER NOT NULL,
    device_scale_factor DECIMAL(2,1) DEFAULT 1.0,
    
    -- Platform info
    platform VARCHAR(50), -- 'Win32', 'MacIntel', etc.
    language VARCHAR(10) DEFAULT 'en-US',
    timezone VARCHAR(50),
    
    -- Browser features
    color_depth INTEGER DEFAULT 24,
    pixel_ratio DECIMAL(3,2) DEFAULT 1.0,
    
    -- Hardware (consistent values)
    hardware_concurrency INTEGER DEFAULT 4,
    device_memory INTEGER DEFAULT 8, -- GB
    
    -- WebGL (hashed for consistency)
    webgl_vendor VARCHAR(100),
    webgl_renderer VARCHAR(100),
    webgl_params_hash VARCHAR(64),
    
    -- Canvas fingerprint (hashed)
    canvas_hash VARCHAR(64),
    
    -- Fonts (subset that's "installed")
    fonts TEXT[],
    
    -- Plugins (minimal, consistent)
    plugins JSONB,
    
    -- Screen info
    screen_width INTEGER,
    screen_height INTEGER,
    screen_color_depth INTEGER,
    
    -- Generated once, never changes
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    
    CONSTRAINT valid_viewport CHECK (viewport_width >= 1024 AND viewport_height >= 768)
);

CREATE INDEX idx_fingerprints_account ON fingerprints(account_id);

-- ============================================
-- FEEDS (Content Sources)
-- ============================================

CREATE TABLE feeds (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    account_id UUID NOT NULL REFERENCES accounts(id) ON DELETE CASCADE,
    
    name VARCHAR(255) NOT NULL,
    description TEXT,
    
    -- Feed configuration
    feed_type VARCHAR(50) NOT NULL, -- 'search', 'list', 'following', 'topics'
    
    -- For search feeds
    search_query TEXT,
    
    -- For list feeds
    list_id VARCHAR(255),
    
    -- For topic feeds
    topics TEXT[],
    
    -- Filters
    min_followers INTEGER,
    max_followers INTEGER,
    verified_only BOOLEAN DEFAULT FALSE,
    exclude_replies BOOLEAN DEFAULT TRUE,
    exclude_retweets BOOLEAN DEFAULT FALSE,
    language_filter VARCHAR(10)[],
    
    -- Scheduling
    check_interval_minutes INTEGER DEFAULT 30,
    last_checked_at TIMESTAMP WITH TIME ZONE,
    
    -- Status
    is_active BOOLEAN DEFAULT TRUE,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_feeds_account ON feeds(account_id);
CREATE INDEX idx_feeds_active ON feeds(is_active) WHERE is_active = TRUE;

-- ============================================
-- CONTENT (Discovered Posts)
-- ============================================

CREATE TABLE content (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    feed_id UUID NOT NULL REFERENCES feeds(id) ON DELETE CASCADE,
    
    -- Platform content ID
    platform_content_id VARCHAR(255) NOT NULL,
    platform VARCHAR(50) DEFAULT 'x',
    
    -- Content metadata
    author_username VARCHAR(255) NOT NULL,
    author_display_name VARCHAR(255),
    author_followers_count INTEGER,
    author_is_verified BOOLEAN DEFAULT FALSE,
    
    content_text TEXT,
    content_type VARCHAR(50), -- 'tweet', 'thread', 'reply'
    media_urls TEXT[],
    
    -- Engagement metrics at discovery
    like_count INTEGER,
    repost_count INTEGER,
    reply_count INTEGER,
    view_count INTEGER,
    
    -- Content analysis
    sentiment_score DECIMAL(3,2), -- -1.0 to 1.0
    topic_tags TEXT[],
    language VARCHAR(10),
    
    -- Processing status
    status VARCHAR(50) DEFAULT 'pending', -- pending, queued, processing, completed, skipped, failed
    
    -- Engagement decision
    decision VARCHAR(50), -- like, follow, repost, skip
    decision_confidence DECIMAL(3,2),
    decision_reason TEXT,
    
    -- Timing
    published_at TIMESTAMP WITH TIME ZONE,
    discovered_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    processed_at TIMESTAMP WITH TIME ZONE,
    engaged_at TIMESTAMP WITH TIME ZONE,
    
    UNIQUE(feed_id, platform_content_id)
);

CREATE INDEX idx_content_feed ON content(feed_id);
CREATE INDEX idx_content_status ON content(status);
CREATE INDEX idx_content_discovered ON content(discovered_at);
CREATE INDEX idx_content_platform ON content(platform_content_id);

-- ============================================
-- ENGAGEMENTS (Actions Taken)
-- ============================================

CREATE TABLE engagements (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    account_id UUID NOT NULL REFERENCES accounts(id) ON DELETE CASCADE,
    content_id UUID REFERENCES content(id) ON DELETE SET NULL,
    
    -- Action details
    action_type VARCHAR(50) NOT NULL, -- 'like', 'follow', 'repost', 'view'
    target_username VARCHAR(255),
    target_content_id VARCHAR(255),
    
    -- Execution details
    status VARCHAR(50) DEFAULT 'pending', -- pending, success, failed, rate_limited
    error_message TEXT,
    
    -- Simulation metrics
    dwell_time_seconds DECIMAL(5,2),
    scroll_count INTEGER,
    mouse_movements INTEGER,
    
    -- Timing
    scheduled_at TIMESTAMP WITH TIME ZONE,
    started_at TIMESTAMP WITH TIME ZONE,
    completed_at TIMESTAMP WITH TIME ZONE,
    
    -- IP/Proxy used
    proxy_id UUID REFERENCES proxies(id) ON DELETE SET NULL,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_engagements_account ON engagements(account_id);
CREATE INDEX idx_engagements_created ON engagements(created_at);
CREATE INDEX idx_engagements_status ON engagements(status);

-- ============================================
-- DAILY STATS (Aggregated Metrics)
-- ============================================

CREATE TABLE daily_stats (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    account_id UUID NOT NULL REFERENCES accounts(id) ON DELETE CASCADE,
    date DATE NOT NULL,
    
    -- Engagement counts
    likes_count INTEGER DEFAULT 0,
    follows_count INTEGER DEFAULT 0,
    reposts_count INTEGER DEFAULT 0,
    views_count INTEGER DEFAULT 0,
    
    -- Dwell time
    total_dwell_time_seconds INTEGER DEFAULT 0,
    avg_dwell_time_seconds DECIMAL(5,2) DEFAULT 0,
    
    -- Content processed
    content_discovered INTEGER DEFAULT 0,
    content_processed INTEGER DEFAULT 0,
    content_skipped INTEGER DEFAULT 0,
    
    -- Health
    detection_events INTEGER DEFAULT 0,
    rate_limit_hits INTEGER DEFAULT 0,
    captcha_solves INTEGER DEFAULT 0,
    
    UNIQUE(account_id, date)
);

CREATE INDEX idx_daily_stats_account ON daily_stats(account_id);
CREATE INDEX idx_daily_stats_date ON daily_stats(date);

-- ============================================
-- DETECTION EVENTS (Security/Compliance)
-- ============================================

CREATE TABLE detection_events (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    account_id UUID NOT NULL REFERENCES accounts(id) ON DELETE CASCADE,
    
    event_type VARCHAR(100) NOT NULL, -- 'captcha', 'rate_limit', 'shadowban_check', 'login_challenge'
    severity VARCHAR(20) NOT NULL, -- 'info', 'warning', 'critical'
    
    -- Event details
    description TEXT,
    platform_response TEXT,
    screenshot_path VARCHAR(500),
    
    -- Resolution
    resolved BOOLEAN DEFAULT FALSE,
    resolved_at TIMESTAMP WITH TIME ZONE,
    resolution_method VARCHAR(100),
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_detection_events_account ON detection_events(account_id);
CREATE INDEX idx_detection_events_created ON detection_events(created_at);
CREATE INDEX idx_detection_events_severity ON detection_events(severity);

-- ============================================
-- SESSIONS (Active Browser Sessions)
-- ============================================

CREATE TABLE browser_sessions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    account_id UUID NOT NULL UNIQUE REFERENCES accounts(id) ON DELETE CASCADE,
    
    -- Session state (encrypted)
    encrypted_cookies TEXT,
    encrypted_local_storage TEXT,
    encrypted_session_storage TEXT,
    
    -- Session metadata
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    last_used_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    expires_at TIMESTAMP WITH TIME ZONE,
    
    -- Status
    is_valid BOOLEAN DEFAULT TRUE,
    invalidation_reason TEXT
);

CREATE INDEX idx_browser_sessions_account ON browser_sessions(account_id);
CREATE INDEX idx_browser_sessions_valid ON browser_sessions(is_valid) WHERE is_valid = TRUE;

-- ============================================
-- AUDIT LOG (Compliance/Debugging)
-- ============================================

CREATE TABLE audit_log (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE SET NULL,
    account_id UUID REFERENCES accounts(id) ON DELETE SET NULL,
    
    action VARCHAR(100) NOT NULL,
    resource_type VARCHAR(50), -- 'account', 'feed', 'content', 'engagement'
    resource_id UUID,
    
    old_values JSONB,
    new_values JSONB,
    
    ip_address INET,
    user_agent TEXT,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_audit_log_user ON audit_log(user_id);
CREATE INDEX idx_audit_log_account ON audit_log(account_id);
CREATE INDEX idx_audit_log_created ON audit_log(created_at);

-- ============================================
-- FUNCTIONS & TRIGGERS
-- ============================================

-- Update timestamp trigger
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Apply to all tables with updated_at
CREATE TRIGGER update_users_updated_at BEFORE UPDATE ON users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_accounts_updated_at BEFORE UPDATE ON accounts
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_proxies_updated_at BEFORE UPDATE ON proxies
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_feeds_updated_at BEFORE UPDATE ON feeds
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Health score update trigger
CREATE OR REPLACE FUNCTION update_account_health()
RETURNS TRIGGER AS $$
BEGIN
    -- Decrease health on detection events
    IF NEW.severity = 'critical' THEN
        UPDATE accounts 
        SET health_score = GREATEST(0, health_score - 20),
            status = CASE WHEN health_score <= 20 THEN 'paused' ELSE status END
        WHERE id = NEW.account_id;
    ELSIF NEW.severity = 'warning' THEN
        UPDATE accounts 
        SET health_score = GREATEST(0, health_score - 5)
        WHERE id = NEW.account_id;
    END IF;
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER detection_event_health_update AFTER INSERT ON detection_events
    FOR EACH ROW EXECUTE FUNCTION update_account_health();
```

---

## 5. Automation Worker Design

### 5.1 State Machine Architecture

```python
"""
Account State Machine

States:
  IDLE ──► ACTIVE ──► PAUSED
   ▲       │    │      │
   │       ▼    │      ▼
   └──── SLEEP   │   SUSPENDED
                │
                ╰──► SHADOWBANNED
"""

class AccountStateMachine:
    """
    Manages account lifecycle through states.
    Ensures proper transitions and side effects.
    """
    
    TRANSITIONS = {
        'idle': ['active', 'sleep'],
        'active': ['idle', 'paused', 'sleep', 'suspended'],
        'sleep': ['idle', 'active'],
        'paused': ['active', 'suspended'],
        'suspended': ['idle', 'active'],
        'shadowbanned': ['suspended']  # Manual intervention required
    }
    
    async def transition(self, account_id: str, new_state: str):
        """Execute state transition with validation"""
        pass
```

### 5.2 Dwell Time Simulator

```python
class DwellTimeSimulator:
    """
    Simulates realistic content consumption.
    Critical for avoiding detection patterns.
    """
    
    def __init__(self, config: AccountConfig):
        self.min_dwell = config.min_dwell_time_seconds
        self.max_dwell = config.max_dwell_time_seconds
        self.scroll_pattern = self._generate_scroll_pattern()
    
    async def consume_content(self, page: Page, content: ContentItem):
        """
        Simulate human reading behavior:
        1. Initial view (2-5s)
        2. Scroll slowly with pauses
        3. Highlight/hover text (optional)
        4. Final pause before decision
        """
        target_dwell = random.uniform(self.min_dwell, self.max_dwell)
        
        # Phase 1: Initial scan
        await asyncio.sleep(random.uniform(2, 5))
        
        # Phase 2: Scroll with natural pauses
        scroll_count = int(target_dwell / random.uniform(8, 15))
        for i in range(scroll_count):
            await self._natural_scroll(page)
            pause = random.uniform(2, 8)
            await asyncio.sleep(pause)
        
        # Phase 3: Final dwell
        remaining = target_dwell - self._elapsed_time()
        if remaining > 0:
            await asyncio.sleep(remaining)
        
        return {
            'dwell_time': target_dwell,
            'scroll_count': scroll_count,
            'completed': True
        }
    
    def _natural_scroll(self, page: Page):
        """Simulate human-like mouse wheel scrolling"""
        distance = random.randint(100, 400)
        speed = random.uniform(0.3, 1.2)  # seconds
        
        # Variable scroll increments
        increments = random.randint(3, 8)
        for i in range(increments):
            step = distance / increments
            # Add some jitter
            step += random.randint(-20, 20)
            page.mouse.wheel(0, step)
            time.sleep(speed / increments)
```

### 5.3 Engagement Decision Tree

```python
class EngagementDecisionTree:
    """
    Determines whether to engage with content.
    Balances educational value vs. natural behavior.
    """
    
    def __init__(self, account_config: AccountConfig):
        self.config = account_config
        self.daily_counters = {
            'likes': 0,
            'follows': 0,
            'reposts': 0
        }
    
    def decide(self, content: ContentItem) -> EngagementDecision:
        """
        Multi-factor decision making:
        1. Rate limit check
        2. Content relevance scoring
        3. Randomness (appears human)
        4. Time since last similar action
        """
        
        # Factor 1: Don't exceed daily limits
        if self.daily_counters['likes'] >= self.config.daily_like_limit:
            return EngagementDecision.skip("Daily like limit reached")
        
        # Factor 2: Content relevance (ML or keyword matching)
        relevance_score = self._score_relevance(content)
        if relevance_score < 0.6:
            return EngagementDecision.skip("Low relevance")
        
        # Factor 3: Random factor (not every good post)
        if random.random() > self.config.like_probability:
            return EngagementDecision.skip("Random skip (natural behavior)")
        
        # Factor 4: Cooldown check
        if not self._check_cooldown('like'):
            return EngagementDecision.skip("Cooldown active")
        
        # Decide action type
        if relevance_score > 0.9 and random.random() < 0.1:
            return EngagementDecision.repost(content)
        elif self._should_follow(content.author):
            return EngagementDecision.follow(content.author)
        else:
            return EngagementDecision.like(content)
    
    def _score_relevance(self, content: ContentItem) -> float:
        """Score content 0.0-1.0 based on configured topics"""
        # Implementation: TF-IDF, embeddings, or keyword matching
        pass
    
    def _should_follow(self, author: Author) -> bool:
        """Decision to follow based on author quality"""
        if self.daily_counters['follows'] >= self.config.daily_follow_limit:
            return False
        
        # Follow criteria
        if author.followers_count < 1000:
            return False  # Skip small accounts
        if not self._is_educational_author(author):
            return False
        if random.random() > self.config.follow_probability:
            return False
        
        return True
```

### 5.4 Stealth Measures

```python
class StealthManager:
    """
    Browser fingerprinting and detection avoidance.
    """
    
    def __init__(self, fingerprint: Fingerprint):
        self.fingerprint = fingerprint
        self.playwright_stealth = PlaywrightStealth()
    
    async def setup_browser_context(self, browser: Browser) -> BrowserContext:
        """
        Configure browser with consistent, realistic fingerprint.
        """
        context = await browser.new_context(
            viewport={
                'width': self.fingerprint.viewport_width,
                'height': self.fingerprint.viewport_height
            },
            user_agent=self.fingerprint.user_agent,
            locale=self.fingerprint.language,
            timezone_id=self.fingerprint.timezone,
            
            # Hardware consistency
            device_scale_factor=self.fingerprint.device_scale_factor,
            
            # Disable automation flags
            bypass_csp=True,
            java_script_enabled=True,
            
            # Persist cookies between sessions
            storage_state=self._load_storage_state() if self._has_storage() else None
        )
        
        # Inject stealth scripts
        await self.playwright_stealth.apply(context)
        
        # Override WebGL
        await context.add_init_script(f"""
            Object.defineProperty(navigator, 'webdriver', {{
                get: () => undefined
            }});
            
            // WebGL vendor override
            const getParameter = WebGLRenderingContext.prototype.getParameter;
            WebGLRenderingContext.prototype.getParameter = function(parameter) {{
                if (parameter === 37445) {{
                    return '{self.fingerprint.webgl_vendor}';
                }}
                if (parameter === 37446) {{
                    return '{self.fingerprint.webgl_renderer}';
                }}
                return getParameter(parameter);
            }};
        """)
        
        return context
    
    async def humanize_mouse(self, page: Page, target_x: int, target_y: int):
        """
        Move mouse with bezier curve (human-like path).
        """
        current_x, current_y = await page.evaluate("() => [window.mouseX, window.mouseY]")
        
        # Generate bezier control points
        points = self._generate_bezier_path(
            (current_x, current_y),
            (target_x, target_y),
            control_points=random.randint(1, 3)
        )
        
        # Move through points with variable speed
        for i, (x, y) in enumerate(points):
            speed = random.uniform(0.01, 0.05)  # seconds per step
            await page.mouse.move(x, y)
            await asyncio.sleep(speed)
            
            # Occasional pause (reading)
            if random.random() < 0.1:
                await asyncio.sleep(random.uniform(0.1, 0.5))
    
    def _generate_bezier_path(self, start, end, control_points=2):
        """Generate realistic mouse path with curves"""
        import numpy as np
        
        # Create control points with randomness
        mid_x = (start[0] + end[0]) / 2
        mid_y = (start[1] + end[1]) / 2
        
        controls = []
        for _ in range(control_points):
            offset_x = random.randint(-100, 100)
            offset_y = random.randint(-50, 50)
            controls.append((mid_x + offset_x, mid_y + offset_y))
        
        points = [start]
        points.extend(controls)
        points.append(end)
        
        # Generate curve points
        curve = self._bezier_curve(points, num_points=random.randint(15, 30))
        return curve
```

### 5.5 Circadian Rhythm Engine

```python
class CircadianRhythmEngine:
    """
    Manages realistic sleep/wake cycles per account.
    Prevents 24/7 activity patterns that trigger detection.
    """
    
    def __init__(self, account_config: AccountConfig):
        self.timezone = pytz.timezone(account_config.timezone)
        self.wake_time = self._parse_time(account_config.wake_time)
        self.sleep_time = self._parse_time(account_config.sleep_time)
        self.active_days = set(account_config.active_days)
    
    def should_be_active(self) -> bool:
        """
        Check if account should be processing content.
        Accounts for weekday vs weekend, random variation.
        """
        now = datetime.now(self.timezone)
        
        # Check day of week
        if now.isoweekday() not in self.active_days:
            return False
        
        # Check time range
        current_time = now.time()
        if self.wake_time <= self.sleep_time:
            # Normal range (e.g., 08:00-23:00)
            if not (self.wake_time <= current_time <= self.sleep_time):
                return False
        else:
            # Overnight range (e.g., 20:00-02:00)
            if not (current_time >= self.wake_time or current_time <= self.sleep_time):
                return False
        
        # Add randomness (not perfectly consistent)
        if random.random() < 0.05:  # 5% chance to vary
            return False
        
        return True
    
    def get_next_active_window(self) -> Tuple[datetime, datetime]:
        """Calculate next period of activity"""
        now = datetime.now(self.timezone)
        
        # Find next active day
        for days_ahead in range(7):
            check_date = now + timedelta(days=days_ahead)
            if check_date.isoweekday() in self.active_days:
                start = check_date.replace(
                    hour=self.wake_time.hour,
                    minute=self.wake_time.minute
                )
                # Add some variance
                start += timedelta(minutes=random.randint(-30, 30))
                
                end = check_date.replace(
                    hour=self.sleep_time.hour,
                    minute=self.sleep_time.minute
                )
                
                return start, end
        
        raise ValueError("No active days configured")
    
    def get_session_length(self) -> int:
        """
        Return realistic session duration in minutes.
        Humans don't spend exactly 30 minutes every time.
        """
        base_session = random.choice([15, 20, 30, 45, 60, 90])
        variance = random.randint(-5, 10)
        return max(10, base_session + variance)
```

---

## 6. Security & Compliance

### 6.1 Encryption Strategy

```python
"""
Encryption at Rest and in Transit
"""

class EncryptionManager:
    """
    Handles all encryption/decryption operations.
    Master key stored in environment, never in code.
    """
    
    def __init__(self, master_key: str):
        self.master_key = master_key
        self.fernet = Fernet(self._derive_key(master_key))
    
    def encrypt_field(self, plaintext: str) -> str:
        """Encrypt sensitive field for database storage"""
        return self.fernet.encrypt(plaintext.encode()).decode()
    
    def decrypt_field(self, ciphertext: str) -> str:
        """Decrypt field from database"""
        return self.fernet.decrypt(ciphertext.encode()).decode()
    
    def encrypt_credentials(self, credentials: dict) -> dict:
        """Encrypt all credential fields"""
        encrypted = {}
        for key, value in credentials.items():
            if key.endswith('_token') or key.endswith('_password') or key.endswith('_key'):
                encrypted[f'encrypted_{key}'] = self.encrypt_field(value)
            else:
                encrypted[key] = value
        return encrypted
```

### 6.2 Audit & Compliance

```python
class AuditLogger:
    """
    Comprehensive audit logging for compliance.
    GDPR, CCPA, and security event tracking.
    """
    
    async def log_event(
        self,
        action: str,
        user_id: Optional[str],
        account_id: Optional[str],
        resource_type: str,
        resource_id: str,
        old_values: Optional[dict],
        new_values: Optional[dict],
        ip_address: str,
        user_agent: str
    ):
        """Log any state-changing operation"""
        
        await self.db.execute("""
            INSERT INTO audit_log (
                user_id, account_id, action, resource_type,
                resource_id, old_values, new_values,
                ip_address, user_agent, created_at
            ) VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, NOW())
        """, user_id, account_id, action, resource_type,
             resource_id, json.dumps(old_values),
             json.dumps(new_values), ip_address, user_agent)
    
    async def get_user_data_export(self, user_id: str) -> dict:
        """GDPR-compliant data export"""
        # Aggregate all user data for right to portability
        pass
    
    async def delete_user_data(self, user_id: str):
        """GDPR-compliant data deletion (right to be forgotten)"""
        # Soft delete with audit trail
        pass
```

---

## 7. Deployment Architecture

### 7.1 Docker Compose Stack

```yaml
# docker-compose.yml
version: '3.8'

services:
  # API Server
  api:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://focusfeed:${DB_PASSWORD}@postgres:5432/focusfeed
      - REDIS_URL=redis://redis:6379/0
      - ENCRYPTION_KEY=${ENCRYPTION_KEY}
      - MANTLE_API_KEY=${MANTLE_API_KEY}
    depends_on:
      - postgres
      - redis
    volumes:
      - ./backend:/app
      - /dev/shm:/dev/shm  # Playwright shared memory
    networks:
      - focusfeed

  # Celery Worker (Automation)
  worker:
    build: ./backend
    command: celery -A focusfeed worker -l info --concurrency=2
    environment:
      - DATABASE_URL=postgresql://focusfeed:${DB_PASSWORD}@postgres:5432/focusfeed
      - REDIS_URL=redis://redis:6379/0
      - ENCRYPTION_KEY=${ENCRYPTION_KEY}
    depends_on:
      - postgres
      - redis
    volumes:
      - ./backend:/app
      - /dev/shm:/dev/shm
    networks:
      - focusfeed
    deploy:
      replicas: 2

  # Celery Beat (Scheduler)
  beat:
    build: ./backend
    command: celery -A focusfeed beat -l info
    environment:
      - DATABASE_URL=postgresql://focusfeed:${DB_PASSWORD}@postgres:5432/focusfeed
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - redis
    networks:
      - focusfeed

  # PostgreSQL
  postgres:
    image: postgres:15-alpine
    environment:
      - POSTGRES_USER=focusfeed
      - POSTGRES_PASSWORD=${DB_PASSWORD}
      - POSTGRES_DB=focusfeed
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./init.sql:/docker-entrypoint-initdb.d/init.sql
    networks:
      - focusfeed

  # Redis
  redis:
    image: redis:7-alpine
    command: redis-server --appendonly yes
    volumes:
      - redis_data:/data
    networks:
      - focusfeed

  # Nginx
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./frontend/build:/usr/share/nginx/html
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - api
    networks:
      - focusfeed

  # Monitoring
  prometheus:
    image: prom/prometheus
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
    networks:
      - focusfeed

  grafana:
    image: grafana/grafana
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=${GRAFANA_PASSWORD}
    volumes:
      - grafana_data:/var/lib/grafana
    networks:
      - focusfeed

volumes:
  postgres_data:
  redis_data:
  grafana_data:

networks:
  focusfeed:
    driver: bridge
```

### 7.2 Environment Configuration

```bash
# .env.example
# Copy to .env and fill in real values

# Database
DB_PASSWORD=secure_random_password_here

# Encryption (generate: openssl rand -base64 32)
ENCRYPTION_KEY=your_32_byte_base64_key_here

# Kimi/Bedrock Mantle (required for LLM features)
MANTLE_API_KEY=your_mantle_api_key_here
MANTLE_BASE_URL=https://bedrock-mantle.us-east-1.api.aws/v1

# Application
DEBUG=false
LOG_LEVEL=INFO
SECRET_KEY=another_random_secret

# External Services (optional)
BRIGHTDATA_USERNAME=your_brightdata_user
BRIGHTDATA_PASSWORD=your_brightdata_pass
TWOCAPTCHA_API_KEY=your_2captcha_key

# Monitoring
GRAFANA_PASSWORD=admin_password
SENTRY_DSN=https://your-sentry-dsn

# X Platform
X_API_KEY=your_x_api_key
X_API_SECRET=your_x_api_secret
```

---

## 8. Implementation Roadmap

### Phase 1: Foundation (Week 1-2)
- [ ] Database setup with migrations
- [ ] FastAPI backend scaffold
- [ ] User authentication system
- [ ] Account management API
- [ ] Basic React dashboard

### Phase 2: Core Automation (Week 3-4)
- [ ] Playwright browser worker
- [ ] Dwell time simulator
- [ ] Engagement decision engine
- [ ] Stealth measures
- [ ] Proxy integration

### Phase 3: Intelligence (Week 5-6)
- [ ] Content relevance scoring
- [ ] Circadian rhythm engine
- [ ] Health monitoring
- [ ] Detection response system
- [ ] Analytics dashboard

### Phase 4: Polish (Week 7-8)
- [ ] Error handling & retries
- [ ] Audit logging
- [ ] Monitoring & alerting
- [ ] Documentation
- [ ] Security hardening

### Phase 5: Scale (Week 9+)
- [ ] Multi-account support
- [ ] Worker auto-scaling
- [ ] Performance optimization
- [ ] Additional platforms (LinkedIn, etc.)
- [ ] Mobile app (React Native)

---

## 9. Testing Strategy

### Unit Tests
```python
# pytest + pytest-asyncio
# Target: 80%+ coverage

class TestDwellTimeSimulator:
    async def test_respects_configured_bounds(self):
        config = AccountConfig(min_dwell=15, max_dwell=30)
        simulator = DwellTimeSimulator(config)
        
        for _ in range(100):
            result = await simulator.simulate()
            assert 15 <= result.dwell_time <= 30

class TestEngagementDecisionTree:
    def test_respects_daily_limits(self):
        config = AccountConfig(daily_like_limit=10)
        tree = EngagementDecisionTree(config)
        tree.daily_counters['likes'] = 10
        
        decision = tree.decide(ContentItem())
        assert decision.action == 'skip'
```

### Integration Tests
```python
# Test with real browser (headed mode)
# Docker compose test environment

async def test_full_engagement_flow():
    """
    Test: Create account → Configure feed → Run worker → Verify engagement
    """
    account = await create_test_account()
    feed = await create_test_feed(account.id)
    
    worker = AutomationWorker()
    await worker.process_feed(feed.id, limit=1)
    
    engagements = await get_engagements(account.id)
    assert len(engagements) > 0
    assert engagements[0].status == 'success'
```

### E2E Tests
```python
# Playwright tests for web dashboard
# Test critical user journeys

async def test_create_account_workflow():
    """User creates account, configures feed, starts automation"""
    page = await browser.new_page()
    await page.goto('http://localhost:3000')
    
    # Login
    await page.fill('[name=email]', 'test@example.com')
    await page.fill('[name=password]', 'password')
    await page.click('button[type=submit]')
    
    # Create account
    await page.click('text=Add Account')
    await page.fill('[name=username]', '@testuser')
    await page.fill('[name=password]', 'x_password')
    await page.click('text=Save Account')
    
    # Verify created
    await expect(page.locator('text=@testuser')).to_be_visible()
```

---

## 10. Risk Assessment & Mitigation

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|---------|------------|
| **Platform ban** | Medium | High | Dedicated accounts, conservative limits, human-like behavior |
| **Detection pattern** | Low-Med | High | Continuous variation, ML-based behavior, health monitoring |
| **Data breach** | Low | Critical | Encryption at rest, least privilege, audit logging |
| **Proxy failure** | Medium | Medium | Multiple providers, health checks, automatic failover |
| **Rate limiting** | Medium | Medium | Built-in rate limiter, exponential backoff, queue management |
| **Shadowban** | Low | High | Health scoring, detection algorithms, automatic throttling |
| **CAPTCHA loops** | Low-Med | Medium | 2captcha integration, human fallback alerts |
| **Legal compliance** | Low | High | GDPR/CCPA compliance, audit logs, data retention policies |

---

## 11. Success Metrics

### Technical Metrics
- **Detection Rate**: < 1% of accounts flagged per month
- **Uptime**: 99.5% automation availability
- **Engagement Success**: > 95% actions completed successfully
- **Response Time**: < 2s API response p99
- **False Positive**: < 5% educational content incorrectly skipped

### User Metrics
- **Content Quality**: User-reported relevance score > 4/5
- **Learning Efficiency**: Time saved vs manual curation
- **Account Health**: Average health score > 80
- **User Retention**: > 80% active after 30 days

---

## 12. Conclusion

This architecture represents a **production-ready, stealth-first approach** to social media content curation automation. The system prioritizes:

1. **Authenticity** over speed (human-like patterns)
2. **Safety** over volume (conservative limits)
3. **Intelligence** over brute force (ML-driven decisions)
4. **Transparency** over opacity (audit trails, health scores)

The modular design allows for:
- **Easy iteration** on individual components
- **Risk isolation** (failure in one area doesn't cascade)
- **Future extensibility** (new platforms, features)

**Next Step**: Begin Phase 1 implementation - database schema and FastAPI foundation.

---

**Document Status**: COMPLETE  
**Review Cycle**: Monthly  
**Owner**: The Architect  
**Stakeholders**: Professor, Development Team