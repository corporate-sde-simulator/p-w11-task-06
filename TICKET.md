# SEC-304: Find and Fix Memory Leak in Cache Service

**Status:** In Progress · **Priority:** High
**Sprint:** Sprint 32 · **Story Points:** 5
**Reporter:** Ops Team · **Assignee:** You (Intern)
**Labels:** `performance`, `memory`, `python`, `debugging`
**Task Type:** Debugging

---

## Description

The cache service is consuming more memory over time. After 24 hours, it uses 4GB.
After 48 hours, the server OOMs. The cache has no eviction policy — it grows forever.

**No markers.** Find the leak by reading the code.

## Symptoms

1. Cache grows without bound (no size limit)
2. Expired entries are never cleaned up
3. Cache stats always report 0 evictions (eviction doesn't work)

## Acceptance Criteria

- [ ] Cache has a maximum size with LRU eviction
- [ ] Expired entries are cleaned up
- [ ] Stats accurately reflect cache state
- [ ] All tests pass
