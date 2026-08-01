# X Algorithm Research - FocusFeed Project
**Researcher Agent Report**  
**Date: August 1, 2026**

## Executive Summary

1. **X Algorithm is open-source** - Full codebase available on GitHub with architecture docs
2. **Rate limits are strict** - 50 likes/retweets per 24 hours, 400 follows/day
3. **Automation detection tracks behavior patterns** - Not just rate, but consistency
4. **Hybrid approach recommended** - API for reading, browser automation for engagement
5. **Stealth requires human-like behavior** - Delays, variation, natural activity patterns

## X Recommendation Algorithm (From GitHub)

**Source:** https://github.com/twitter/the-algorithm

### How It Works

The X recommendation system has 5 main stages:

1. **Candidate Generation**
   - Finds ~1,500 candidate tweets per request
   - Sources: People you follow, recommended accounts, trending topics
   - Uses SimClusters algorithm for community detection

2. **Heavy Ranker**
   - ML model scores each candidate (0-1 score)
   - Predicts engagement probability (like, retweet, reply)
   - Considers: content quality, recency, author authority

3. **Heuristics & Filtering**
   - Removes duplicates
   - Filters blocked/muted accounts
   - Applies visibility rules

4. **Mixing**
   - Combines "For You" vs "Following" sources
   - Balances content types (text, images, videos)
   - Ensures diversity

5. **Visibility Filtering**
   - Safety filters (NSFW, abuse)
   - Legal compliance
   - Quality thresholds

### What the Algorithm Rewards

**High Priority Signals:**
- Engagement probability (will you interact?)
- Recency (newer content)
- Media richness (images/videos)
- Author authority (verified, high followers)
- Your past interactions (likes predict future likes)

**Key Insight for FocusFeed:**
The algorithm learns fast. If you consistently engage with AI/dev content, it will flood your feed with it within 2-3 days.

## X API Rate Limits (Critical for FocusFeed)

### Free Tier (Essential Access)
- Tweet lookup: 500/month
- Post tweet: 500/month  
- Timeline: 1,500/month
- Limited search access

### Basic Tier ($100/month)
- 10,000 tweets/month
- Search API: 10K requests/month
- Better rate limits
- Recommended for FocusFeed

### Hard Limits (All Tiers)
| Action | Limit | Notes |
|--------|-------|-------|
| Like tweet | ~50 per 24 hours | Soft limit, varies |
| Retweet | ~50 per 24 hours | Same as likes |
| Follow | ~400 per day | Strict limit |
| Unfollow | ~400 per day | Same as follow |
| Reply | ~1,000 per day | Higher limit |

**Critical:** Exceeding limits = temporary suspension or permanent ban

## Automation Detection & Anti-Bot Measures

### How X Detects Automation

**1. Behavioral Patterns**
- Too consistent (always active same times)
- No natural pauses between actions
- Identical action sequences
- Perfectly timed intervals
- No scrolling/reading time

**2. Technical Signals**
- Same IP address for multiple accounts
- Suspicious user agents (headless browsers)
- Missing browser fingerprints
- JavaScript not executing
- Canvas/WebGL fingerprints missing

**3. Content Patterns**
- Only likes/retweets, no original content
- Repetitive hashtags
- Spam-like behavior
- No natural conversation flow

**4. Session Patterns**
- 24/7 activity (humans sleep)
- Immediate engagement (no reading time)
- Always from same location

### Red Flags to Avoid

✗ **Never Do:**
- Like 50 tweets in 5 minutes
- Follow 100 accounts in 1 hour
- Same IP for multiple accounts
- No delays between actions
- Perfectly scheduled posts
- Only automation, no manual use

✓ **Do Instead:**
- Space actions 30-120 seconds apart
- Vary timing (not exactly every 60 seconds)
- Use residential VPN/proxy
- Mix manual and automated activity
- Post original content occasionally
- Have realistic sleep schedules

## Strategic Recommendations for FocusFeed

### 1. Account Strategy
- **Use dedicated learning account** (don't risk main)
- Build persona from scratch (no followers initially)
- Age account 1-2 weeks before heavy automation

### 2. Hybrid Automation Approach
- **API Layer:** Read timeline, search, get recommendations
- **Browser Layer:** Like, retweet, follow (with Playwright)
- Rate limit browser actions more strictly

### 3. Human-Like Behavior
```python
# Good: Random delays
import random
time.sleep(random.uniform(30, 120))  # 30-120 seconds

# Good: Variable session lengths
session_duration = random.uniform(10, 45)  # 10-45 minutes

# Good: Natural sleep
if is_night_time():
    sleep_until_morning()
```

### 4. Content Strategy
- **Phase 1 (Week 1):** Follow 10-20 high-quality AI/dev accounts
- **Phase 2 (Week 2):** Start light engagement (5-10 likes/day)
- **Phase 3 (Week 3+):** Increase gradually, add replies
- **Ongoing:** Post 1-2 original tweets per week

### 5. Technical Stealth
- Rotate user agents (use `fake-useragent` library)
- Clear cookies between sessions
- Vary viewport size
- Use headful mode (not headless) for critical actions
- Implement mouse movements (Playwright can do this)

### 6. Monitoring & Safety
- Check for rate limit warnings in API responses
- Watch for "unusual activity" emails
- Monitor engagement rates (sudden drops = shadowban)
- Have backup accounts ready
- Pause immediately if any warning signs

### 7. Implementation Phases

**Week 1:** Setup & Observation
- Create account, follow target accounts
- No automation, just observe feed

**Week 2:** Light Engagement
- 5-10 likes per day
- Manual + light automation
- Test rate limits

**Week 3:** Medium Engagement
- 20-30 likes per day
- Mix likes and retweets
- Start occasional replies

**Week 4+:** Full Operation
- Up to 40-50 likes/day (limit)
- Full content mix
- Monitor and adjust

## Tools & Libraries Recommended

**Python Stack:**
- `tweepy` - X API wrapper (v2.0+)
- `playwright` - Browser automation
- `fake-useragent` - Generate realistic user agents
- `schedule` - Task scheduling
- `requests` - HTTP requests with retry logic
- `python-dotenv` - Environment variable management

**Infrastructure:**
- Residential proxy/VPN (rotate IPs)
- PostgreSQL - Store account data, logs
- Redis - Task queue, rate limiting
- Docker - Containerize for consistency

## Risk Assessment

| Risk | Likelihood | Mitigation |
|------|------------|------------|
| Rate limit hit | Medium | Strict rate limiting, monitoring |
| Shadowban | Low-Medium | Human-like behavior, natural patterns |
| Permanent ban | Low | Use dedicated account, not main |
| IP blacklist | Low | Use rotating residential proxies |

## Next Steps

1. ✅ **Research complete** (this document)
2. ⏳ **Create test X account** (waiting for credentials)
3. ⏳ **Set up API access** (Basic tier recommended)
4. ⏳ **Build core automation** (API + browser hybrid)
5. ⏳ **Test with small interactions**
6. ⏳ **Scale gradually over 2-3 weeks**
7. ⏳ **Build dashboard for control**

## Conclusion

**FocusFeed is feasible.** The X algorithm can be manipulated through consistent, strategic engagement with educational content. The key is patience and stealth - rapid automation gets banned, gradual, human-like automation works.

**Success factors:**
- Start slow (weeks, not days)
- Prioritize human-like behavior
- Use dedicated account
- Monitor constantly
- Have backup plans

---
**Research Status: COMPLETE**  
**Agent: The Researcher**  
**Ready for Architect to design system**
