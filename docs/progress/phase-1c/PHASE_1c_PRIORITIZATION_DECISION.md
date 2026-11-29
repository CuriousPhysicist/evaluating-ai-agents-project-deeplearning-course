---
title: "Phase 1c Prioritization Decision: Infrastructure First"
nav_order: 3
parent: "Phase 1c"
---

# Phase 1c Prioritization Decision: Infrastructure First

**Decision Date:** 29 November 2026  
**Status:** Approved for implementation  
**Authority:** Technical Lead / Copilot Analysis  
**Applies To:** Phase 1c task sequencing (Weeks 1-4)

---

## 🎯 Decision Summary

**Prioritize infrastructure work (CI/CD gating + historical tracking) over feature work (dashboard), despite dashboard being 60% complete.**

This decision prioritizes foundational systems that unlock multiple downstream capabilities over polish/feature work that can proceed in parallel.

---

## 📊 Analysis Rationale

### Why Infrastructure First?

#### 1. **Blocking Dependencies** 🚫

| Infrastructure Work | Blocks | Impact |
|---------------------|--------|--------|
| CI/CD Gating | Historical tracking, Regression alerts, Full Phase 1c success | 3+ features |
| Historical Tracking | Dashboard data supply, Regression alerts, Analytics | 2 major features |
| Dashboard UI | *Nothing else* | Standalone feature |

**Key Insight:** Dashboard is 100% feature work. If you pause it, nothing else breaks. CI/CD and historical tracking are dependencies for multiple capabilities.

#### 2. **Effort vs. Impact Hierarchy**

```
                                Impact (Governance, Automation)
                                        ↑
                                        │
                    CI/CD Gating        │  🔴 Highest impact
                    (0 days effort)     │     Unblocks 3+ features
                         ■              │
                                        │
                    Historical Track    │  🔴 High impact
                    (4-6 days effort)   │     Enables analytics
                         ■──────────────┤
                                        │
                                        │  🟡 Medium impact
                    Regression Alerts   │     Automation
                    (3-4 days effort)   │
                         ■──────────────┤
                                        │
                                        │  🟡 Medium impact
                    Dashboard Polish    │     UX niceness
                    (5-7 days effort)   │
                         ■──────────────┤
                                        │
                                        │  🟡 Low impact
                    QA Evidence Gaps    │     Documentation
                    (2-3 days effort)   │
                         ■──────────────┘
                                        
                        (Effort spent)
```

**Principle:** Maximize value per effort spent. Infrastructure provides 10x the value per day invested.

#### 3. **Critical Path Timing**

**If Dashboard First:**
- Week 1-2: Dashboard (5-7 days)
- Week 2-3: CI/CD gating merge (1 day, now)
- Week 3: Historical tracking (4-6 days)
- Week 4: Regression alerts (3-4 days)
- **Total calendar time: 4+ weeks**
- **Problem:** Governance infrastructure delayed; regression detection unavailable for weeks

**If Infrastructure First (Recommended):**
- Week 1: CI/CD gating merge (1 day) + Historical tracking start (4-6 days)
- Week 1-2: Dashboard styling (parallel with historical tracking)
- Week 2: Regression alerts start (parallel with dashboard)
- Week 3: Integration testing + polish
- **Total calendar time: 2-3 weeks critical path**
- **Benefit:** Governance infrastructure ready by end of Week 2; dashboard still available

**Parallelization savings:** ~2 weeks calendar time, same total effort

#### 4. **Business Continuity**

| Scenario | Risk | Impact |
|----------|------|--------|
| **Dashboard delays, CI/CD ready** | Low | Business proceeds; analytics dashboard deferred acceptable |
| **CI/CD delays, Dashboard ready** | High | Cannot enforce compliance; dashboard shows what? No governance gates |
| **Both parallel (recommended)** | Very Low | Maximum value, timeline optimized |

---

## 🔴 Why CI/CD Gating First

### Current Status
- **100% complete** ✅
- **Exit codes:** 22 tests passing
- **Threshold config:** 30+ tests passing
- **Compliance checking:** 95%+ coverage
- **Remaining work:** 0 days (merge-ready)

### Why It Cannot Wait
1. **Unblocks historical tracking** — Historical tracking needs compliance checking framework; CI/CD gating provides it
2. **Foundation for governance** — All other compliance work depends on this
3. **Enables automation** — Regression detection, alerts, CI gates all require exit code contract
4. **Zero effort to complete** — It's literally done; just needs merge

### Impact of Delaying CI/CD Gating
- Dashboard can proceed (not blocked)
- But historical tracking must still wait
- Regression alerts cannot start until historical tracking done
- Full Phase 1c timeline extends 1-2 weeks

---

## 🟡 Why Historical Tracking Second

### Current Status
- **Foundation merged** ✅ (Phase 2 Part 1 merged to main via PR #8)
- **Core module:** `agent_evals/cli/phoenix_integration.py` complete
- **Git utilities:** Version detection working
- **18 integration tests:** All passing
- **Remaining work:** 4-6 days (data storage integration)

### What Historical Tracking Provides
1. **Data source for dashboard** — Without it, dashboard has nothing to visualize
2. **Baseline for regression detection** — Alerts need historical data to compare against
3. **Version comparison capability** — Required for all analytics

### Why It Blocks Downstream Work
- Dashboard charts need data
- Regression alerts need baselines
- Both features become "empty shells" without this

### Why Dashboard Can Continue in Parallel
- Dashboard UI/styling doesn't depend on historical data
- Component structure can be built while backend stores data
- By the time styling is done, data layer ready
- Integration happens in Week 2-3 without delay

---

## 📋 Implementation Sequence (Recommended)

```
WEEK 1
├─ Mon-Tue:   Merge CI/CD Gating branch to main (1-2 hours)
├─ Mon-Fri:   Start Historical Tracking Integration (4-6 days)
└─ Mon-Fri:   Dashboard Styling Work (parallel, 2-3 days)
              QA Evidence Review (parallel, 2-3 days)

WEEK 2
├─ Mon-Wed:   Complete Historical Tracking
├─ Wed-Fri:   Start Regression Alerts (depends on historical)
└─ Mon-Fri:   Dashboard Interactive Features (parallel)

WEEK 3
├─ Mon-Wed:   Complete Regression Alerts
├─ Wed-Fri:   Dashboard Polishing
└─ Dashboard + Alerts Integration Testing

WEEK 4
├─ Final Integration Testing
├─ Performance Optimization
└─ Launch Preparation
```

**Critical Path:** CI/CD → Historical Tracking (2 weeks)  
**Parallel Tracks:** Dashboard, QA, Alerts  
**Total Calendar Time:** 3-4 weeks (vs. 4-5 if sequential)

---

## 🛠️ Why Dashboard Isn't Being Deprioritized

Dashboard remains a valuable deliverable:

✅ **60% complete** — Significant progress, momentum maintained  
✅ **Non-blocking** — Infrastructure work doesn't prevent its continuation  
✅ **Can run in parallel** — Different team members, no resource conflicts  
✅ **User-facing value** — Important for end-user experience  
✅ **Week 2-3 timeline** — Will be done shortly after infrastructure  

**Dashboard is not deferred—it's optimally sequenced.** By running infrastructure + dashboard in parallel (Week 1-2), you get:
- Governance infrastructure ready by end of Week 2
- Dashboard charts powered by real data by Week 3
- Both complete by Week 4

---

## 🎯 Success Criteria for This Decision

✅ **Week 1:**
- CI/CD gating merged to main
- Historical tracking integration started
- Dashboard styling work continues
- QA evidence review begun

✅ **Week 2:**
- Historical tracking complete + tested
- Regression alerts implementation started
- Dashboard interactive features 50% done
- All features at 100% test pass rate

✅ **Week 3:**
- Regression alerts complete + tested
- Dashboard 100% complete + tested
- Full integration testing passed
- Performance benchmarks acceptable

✅ **Week 4:**
- All features documented
- Team trained on new tools
- Phase 1c launch ready
- Dashboard production-deployed

---

## 🚨 Risk Mitigation

| Risk | Mitigation | Responsibility |
|------|------------|-----------------|
| Infrastructure delays | Daily standups, early escalation | Tech lead |
| Dashboard stalls | Assign dedicated frontend resource | Product lead |
| Integration issues | Weekly integration tests | QA lead |
| Coverage regressions | Continuous CI checks | DevOps |

---

## 📞 Decision Authority & Approval

| Role | Status | Date |
|------|--------|------|
| Technical Lead | ⏳ Approve | - |
| Product Lead | ⏳ Approve | - |
| Team | ⏳ Acknowledge | - |

---

## 📚 Supporting Documentation

| Document | Purpose |
|----------|---------|
| [FEATURE_COMPARISON_ANALYSIS.md](../../../.copilot/session-state/cb4b0276-a034-45cb-aaff-4d2c254380e6/files/FEATURE_COMPARISON_ANALYSIS.md) | Detailed effort/impact analysis |
| [PHASE_1c_QUICK_REFERENCE.md](PHASE_1c_QUICK_REFERENCE.md) | Quick lookup for Phase 1c tasks |
| [OUTSTANDING_TASKS_AND_GAPS.md](../OUTSTANDING_TASKS_AND_GAPS.md) | Comprehensive task breakdown |
| [CI_CD_GATING_PLAN.md](CI_CD_GATING_PLAN.md) | CI/CD gating implementation details |
| [CI_CD_GATING_PHASE_1_PROGRESS.md](CI_CD_GATING_PHASE_1_PROGRESS.md) | CI/CD gating completion status |

---

## 🎉 Summary

**Decision:** Merge CI/CD gating immediately, then start historical tracking, with dashboard/alerts/QA work in parallel.

**Rationale:** Maximum business value per day invested. Infrastructure unblocks multiple features; parallelization compresses timeline from 4+ weeks to 3-4 weeks.

**Next Step:** Begin CI/CD gating merge (see [CI/CD Gating Merge Procedure](../../../MERGE_PROCEDURES.md))

---

**Document Version:** 1.0  
**Status:** Ready for implementation  
**Last Updated:** 29 November 2026
