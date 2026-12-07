# Changelog

This file tracks skill development versions, not separate public releases.

## V0.5 — Single-file Export & Guided Selection (Beta candidate)

- Fix BUG-006: export all selected events into one ICS file.
- Preserve RRULE and EXDATE for compatible recurring sessions.
- Add startup guidance and preselect a single valid event.
- Add labelled group-level Select all, live selection count and optional review.
- Display selection and generation together; highlight Generate ICS after review.
- Pending: fresh-chat activation, interactive UI and iPhone multi-event import tests.

## V0.4 — Simplified UX (Beta Candidate)

- Simplify the workflow to Snap. Select. Generate.
- Standardize the welcome screen and interactive selection interface.
- Automatically select single events and support group and individual date selection.
- Add optional event review and direct ICS generation.
- Display tappable ICS files for calendar import and sharing.
- Package the skill with reusable UI assets, without personal calendar configuration.
- Pending: standalone skill testing and iPhone file-sharing validation.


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
