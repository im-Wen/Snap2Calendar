# Changelog

This file tracks skill development versions, not separate public releases.

## V0.3 — ICS Output (In Development)

- Replace user-facing JSON with ICS files.
- Prefer recurring events (`RRULE`) and cancellation exceptions (`EXDATE`).
- Remove Apple Shortcuts and mandatory destination-calendar selection from the proposed workflow.
- Verified recurring imports and cancellation handling on iPhone 11 using Calendars 5.
- Pending: skill update, file validation script, irregular dates, individual session changes, unrelated event imports, cross-platform and standalone skill testing.

## V0.2 — Adaptive Workflows

- Support simple events, registered programs, and flexible activities.
- Add event grouping, selection, editing, smart suggestions, calendar configuration, and one final confirmation.
- Generate structured JSON.
- Complete six regression scenarios covering 26 confirmed events.
- Explore Apple Shortcuts integration; discontinued due to setup and iOS compatibility issues.

## V0.1 — Initial Prototype

- Extract events from photos and screenshots.
- Establish the Snap. Select. Confirm. workflow.
- Explore interactive selection and structured event data.
