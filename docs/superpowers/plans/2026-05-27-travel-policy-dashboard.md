# Travel Policy Dashboard Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a static dashboard that turns the 2025 travel policy document into an employee lookup and manager review tool.

**Architecture:** The dashboard is a no-build static web app. Structured policy data and lookup helpers live in `src/policy-data.js`; UI rendering and interaction live in `src/dashboard.js`; tests exercise lookup helpers through Node.

**Tech Stack:** HTML, CSS, vanilla JavaScript, Node built-in test runner/assertions.

---

### File Structure

- Create: `index.html` for the dashboard shell.
- Create: `src/styles.css` for responsive dashboard styling.
- Create: `src/policy-data.js` for policy constants and lookup helpers.
- Create: `src/dashboard.js` for rendering and browser interactions.
- Create: `tests/policy-data.test.js` for Node tests.

### Task 1: Policy Data Tests

- [ ] Create `tests/policy-data.test.js` with tests for domestic lookup, overseas lookup, document requirements, and settlement deadlines.
- [ ] Run `node --test tests/policy-data.test.js` and verify it fails because `src/policy-data.js` does not exist.

### Task 2: Policy Data Module

- [ ] Create `src/policy-data.js` with structured data extracted from the Word document.
- [ ] Export `policyData`, `getTravelSummary`, `getRequiredDocuments`, and `getSettlementDeadline`.
- [ ] Run `node --test tests/policy-data.test.js` and verify all tests pass.

### Task 3: Dashboard UI

- [ ] Create `index.html`, `src/styles.css`, and `src/dashboard.js`.
- [ ] Render metadata cards, travel controls, allowance cards, approval/settlement panels, required documents, manager alerts, and revision history.
- [ ] Verify the dashboard opens from `index.html` and updates when travel type or grade changes.

### Task 4: Final Verification

- [ ] Run `node --test tests/policy-data.test.js`.
- [ ] Inspect generated files for broken references.
- [ ] Open the dashboard in a browser if available and check desktop/mobile layout.
