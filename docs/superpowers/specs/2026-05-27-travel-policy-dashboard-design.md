# Travel Policy Dashboard Design

## Goal

Build a single-page dashboard based on `C:\Users\user\Documents\20260527\출장규정_2025.docx` that helps employees and managers quickly check travel expense limits, approval rules, and settlement requirements.

## Scope

The dashboard will focus on two practical workflows:

- Employee lookup: choose domestic or overseas travel and a job grade to see transport, lodging, daily allowance, approval timing, and required documents.
- Manager review: scan settlement deadlines, required evidence, exception rules, and policy update history.

The dashboard will not connect to ERP, upload receipts, calculate live exchange rates, or modify the source Word document.

## Architecture

Use a static HTML/CSS/JavaScript app so the user can open it directly in a browser. Keep the policy data and derived lookup functions in `src/policy-data.js`, the UI behavior in `src/dashboard.js`, and the visual shell in `index.html` plus `src/styles.css`.

## Data Model

Policy data will include:

- Metadata: document number, version, effective date, department, security grade.
- Domestic rules: approval deadline, transport guidance, lodging limits by grade and region, daily allowance by grade, settlement deadline, required documents.
- Overseas rules: approval deadline, flight class by grade and distance, lodging limits by grade, regional multipliers, daily allowance by grade, settlement deadline, required documents.
- Special rules: emergency handling, cancellation/change rules, long-term travel note.
- Revision history.

## UI Design

The first viewport will show a compact dashboard, not a landing page. It will include document status metrics, a travel-type segmented control, a grade selector, key allowance cards, approval and settlement panels, required-document checklist, and manager alerts.

The visual style should be work-focused: dense, calm, readable, and easy to scan. Avoid decorative hero sections and oversized marketing composition.

## Testing

Add Node-based tests for policy lookup behavior:

- Domestic grade lookup returns lodging and daily allowance.
- Overseas grade lookup returns lodging, flight, and daily allowance.
- Required documents differ between domestic and overseas travel.
- Settlement deadlines differ between domestic and overseas travel.

Manual verification will include opening the final HTML and checking layout and interactions.
