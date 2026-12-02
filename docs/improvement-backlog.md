# Snap2Calendar — Improvement Backlog

## 1. Document Information

| Field | Details |
|---|---|
| Project | Snap2Calendar |
| Current Version | V0.1 |
| Created Date | 2026-12-01 |
| Source | V0.1 Functional Testing |
| Document Status | Proposed |

## 2. Purpose

This document records functional and usability improvements
identified during the initial V0.1 testing round.

The primary goal is to improve the accuracy, reliability,
and usability of Snap2Calendar while minimizing unnecessary
user interaction.

## 3. Design Principles

- Minimize manual input.
- Prefer interactive controls over text commands.
- Automatically suggest reasonable values when appropriate.
- Clearly distinguish extracted and suggested information.
- Allow users to review and modify event information.
- Keep users in control of calendar creation.
- Support both simple and complex schedules.
- Avoid displaying unnecessary technical information.
- Preserve original extracted schedule data.
- Require confirmation before generating final output.

## 4. Improvement Summary

| ID | Improvement | Priority | Status |
|---|---|---|---|
| IMP-001 | Automatic event count validation | High | Proposed |
| IMP-002 | Consistent interactive controls | High | Proposed |
| IMP-003 | Editable event dates and times | High | Proposed |
| IMP-004 | Workflow navigation | Medium | Proposed |
| IMP-005 | Duplicate event detection | Medium | Proposed |
| IMP-006 | Copy batch to another calendar | Medium | Proposed |
| IMP-007 | Simplify user-facing messages | Medium | Proposed |
| IMP-008 | Compact complex schedule interface | High | Proposed |
| IMP-009 | Automated JSON schema validation | High | Proposed |
| IMP-010 | Partial-selection indicators | Medium | Proposed |
| IMP-011 | Appointment duration selector | High | Proposed |
| IMP-012 | Intelligent event title generation | Medium | Proposed |
| IMP-013 | Intelligent year estimation | High | Accepted |
| IMP-014 | Simplified single-session workflow | High | Proposed |
| IMP-015 | Hierarchical session selection | High | Proposed |

## 5. Detailed Improvement Requirements

### IMP-001 — Automatic Event Count Validation

**Module:** Event Extraction and Validation

**Related defect:** BUG-004

#### Current Problem

Reported event counts may not match the detailed
extracted records.

#### Proposed Requirements

- Calculate totals directly from extracted records.
- Distinguish activity types, weekly time slots,
  and individual sessions.
- Recalculate counts after selection or deselection.
- Exclude cancelled sessions from selectable event counts.
- Verify that the final event_count matches the
  number of records in the events array.

#### Acceptance Criteria

All displayed event counts are consistent with
their corresponding event records.

---

### IMP-002 — Consistent Interactive Controls

**Module:** User Interface

**Related defect:** BUG-003

#### Current Problem

Some workflows provide interactive controls while
others require users to enter text commands.

#### Proposed Requirements

- Use checkboxes for multiple selections.
- Use radio buttons for single selections.
- Use buttons for common actions.
- Use editable fields for event information.
- Provide interactive controls whenever supported.
- Retain text and voice input as optional alternatives.

#### Acceptance Criteria

Users can complete a normal workflow without typing
or speaking when interactive controls are supported.

---

### IMP-003 — Editable Event Dates and Times

**Module:** Event Review and Editing

#### Proposed Requirements

Allow users to edit:

- Event title.
- Start date.
- End date.
- Start time.
- End time.
- Duration.
- Location.
- Notes.

Use date and time pickers when supported.

Revalidate event information after every modification.

#### Acceptance Criteria

Users can modify event information without restarting
the extraction workflow.

---

### IMP-004 — Workflow Navigation

**Module:** Workflow Management

#### Proposed Requirements

Provide clear navigation actions:

- Continue.
- Back.
- Edit.
- Change selection.
- Change calendar.
- Confirm.
- Cancel.

Preserve previously entered information when navigating
between steps.

#### Acceptance Criteria

Users can return to an earlier step without losing
valid selections or modifications.

---

### IMP-005 — Duplicate Event Detection

**Module:** Event Validation

#### Proposed Requirements

Identify potential duplicate events using:

- Target calendar.
- Event title.
- Start date.
- Start time.
- End date.
- End time.

Display a warning when a potential duplicate is detected.

Allow the user to keep or remove the event.

Do not automatically delete or exclude potential duplicates.

#### Acceptance Criteria

Potential duplicates are identified and presented for
user review.

#### Limitation

Before calendar integration is implemented, duplicate
detection is limited to event batches available within
the current workflow or conversation.

---

### IMP-006 — Copy Batch to Another Calendar

**Module:** Schedule Reuse

#### Current Problem

Starting another batch and copying an existing batch
currently have similar behaviour.

#### Proposed Requirements

Distinguish the following actions:

1. Select other activities.
2. Copy the current batch.
3. Upload a new schedule.
4. Finish.

When copying a batch:

- Preserve confirmed event selections.
- Preserve event modifications.
- Allow selection of another target calendar.
- Require a new confirmation.

#### Acceptance Criteria

Users can copy confirmed events to another target calendar
without repeating activity and session selection.

---

### IMP-007 — Simplify User-Facing Messages

**Module:** User Experience

#### Proposed Requirements

- Display only information relevant to the current step.
- Avoid repeating previously confirmed information.
- Avoid displaying unnecessary validation tables.
- Present warnings only when relevant.
- Separate technical testing information from the
  normal user interface.

#### Acceptance Criteria

Users can complete the workflow with minimal reading
and unnecessary interaction.

---

### IMP-008 — Compact Complex Schedule Interface

**Module:** Event Selection Interface

#### Current Problem

Large schedules may contain dozens of activity groups
and hundreds of individual sessions.

Displaying all information at once creates excessive
scrolling and makes selection difficult.

#### Proposed Requirements

- Group related activities together.
- Support expandable and collapsible sections.
- Display weekdays, times, and age requirements.
- Display individual dates only when needed.
- Support compact layouts for mobile devices.
- Keep the selected event count easy to access.
- Consider fixed navigation controls where supported.

#### Acceptance Criteria

Users can locate and select activities within a large
schedule without reviewing every individual event.

---

### IMP-009 — Automated JSON Schema Validation

**Module:** Structured Output

#### Proposed Requirements

Validate generated JSON against calendar-event.json.

Validation should include:

- Required properties.
- Supported data types.
- Date formats.
- Time formats.
- Allowed status values.
- All-day event rules.
- Additional property restrictions.

Additional business rules should validate:

- Event count consistency.
- Date and time ordering.
- Configured target calendar.
- Excluded calendar restrictions.
- Cancellation handling.

#### Acceptance Criteria

Invalid JSON is detected before it is passed to
a calendar integration or conversion module.

#### Implementation Note

JSON schema validation and additional business-rule
validation should be implemented in the code development
phase using VS Code or an equivalent environment.

---

### IMP-010 — Partial-Selection Indicators

**Module:** Event Selection Interface

#### Proposed Requirements

Activity group checkboxes should support three states:

- Unselected: no sessions selected.
- Selected: all valid sessions selected.
- Partially selected: some sessions selected.

Display the selected session count for each group.

#### Acceptance Criteria

Users can immediately identify whether none, some,
or all sessions in an activity group are selected.

---

### IMP-011 — Appointment Duration Selector

**Module:** Event Review and Editing

**Source:** Doctor's appointment test, TD-003

#### Current Problem

When an appointment end time is missing, the user
must manually provide an end time or duration.

#### Proposed Requirements

When an appointment has a start time but no end time:

- Suggest a default duration of 30 minutes.
- Provide common duration options:
  - 15 minutes.
  - 30 minutes.
  - 45 minutes.
  - 60 minutes.
  - 90 minutes.
  - Custom duration.
- Automatically calculate the end time.
- Recalculate the end time when the start time
  or duration changes.
- Handle appointments extending into the next day.
- Identify the default duration as a suggested value.

If the source provides an explicit end time, preserve it.

#### Acceptance Criteria

A user can accept or change the suggested duration
without manually calculating the end time.

#### Example

Start time: 3:00 PM
Suggested duration: 30 minutes
Calculated end time: 3:30 PM

---

### IMP-012 — Intelligent Event Title Generation

**Module:** Event Extraction

**Source:** Doctor's appointment test, TD-003

#### Current Problem

Automatically generated event titles may omit
important information available in the source.

#### Proposed Requirements

Generate meaningful and concise event titles.

For appointments, consider available information such as:

- Patient or participant name.
- Appointment type.
- Doctor or service provider name.

For activities, consider:

- Activity name.
- Program name.
- Relevant group or level.

Do not invent unavailable names or information.

Allow users to edit the generated title.

#### Example

Before:

Patient - Doctor's appointment

After:

Patient - Appointment with Dr. A

#### Acceptance Criteria

Generated titles contain relevant available information
and are easy to recognize in a calendar.

---

### IMP-013 — Intelligent Year Estimation

**Module:** Date and Time Validation

**Source:** Youth Drumming Circle test, TD-007

#### Current Problem

Some posters contain dates and weekdays but do not
specify a year.

#### Proposed Requirements

When the year is missing:

- Evaluate possible years.
- Compare dates with stated weekdays.
- Consider the current date and source context.
- Suggest the most likely year.
- Explain the reason briefly.
- Allow the user to confirm or change the year.
- Revalidate dates after a year change.
- Display a past-event warning when applicable.

Do not silently assign an estimated year.

Do not automatically move a past event into the future.

#### Example

Source dates:

- Wednesday, July 8.
- Wednesday, July 22.
- Wednesday, August 5.
- Wednesday, August 19.

Suggested year: 2026

Reason: All listed dates match the stated weekdays.

#### Acceptance Criteria

The user can confirm a suggested year or enter
a different year without restarting extraction.

#### Status

Accepted design improvement.
Implementation and regression testing are pending.

---

### IMP-014 — Simplified Single-Session Workflow

**Module:** Workflow Management

**Source:** Public skating schedule test, TD-008

#### Current Problem

After selecting one session from a large schedule,
the system may continue displaying irrelevant
selection statistics or unnecessary steps.

#### Proposed Requirements

When only one session is selected:

- Display the selected event.
- Hide unnecessary unselected-session statistics.
- Allow event review and editing.
- Proceed directly to calendar selection when
  required information is complete.
- Retain final user confirmation.

#### Acceptance Criteria

Selecting one session from a complex schedule results
in a simplified workflow similar to a single event.

---

### IMP-015 — Hierarchical Activity and Session Selection

**Module:** Event Selection Interface

**Source:** YMCA Youth Programs test, TD-009

#### Current Problem

Selecting individual sessions from a large schedule
requires repeated text or voice interaction.

#### Proposed Requirements

Organize event selections using the following hierarchy:

1. Activity name.
2. Weekday, time slot, and relevant age group.
3. Individual session dates.

Support:

- Multiple activity selection.
- Multiple weekday and time-slot selection.
- Individual date selection.
- Expand and collapse controls.
- Select all.
- Deselect all.
- Partial-selection indicators.
- Dynamic selected event counts.
- A selected-event summary.
- Clear navigation controls.

Cancelled or invalid sessions must not be selectable
until the relevant validation issues are resolved.

Activity groups with different times or age requirements
must remain distinguishable.

#### Example

Active Kids
Monday, 10:00-11:00 AM
Age 0-6

- [ ] January 5
- [x] January 12
- [ ] January 19
- [ ] January 26

Dodgeball
Thursday, 5:15-6:15 PM
Age 7-12

- [ ] February 5
- [x] February 12
- [x] February 19
- [ ] February 26

Selected events: 3

Available actions:

- Clear selection.
- Review selected events.
- Continue to calendar selection.

#### Acceptance Criteria

- Users can select individual dates from multiple activities.
- Selecting an activity can select all its valid sessions.
- Users can deselect individual sessions.
- Selected counts update correctly.
- Unselected sessions are excluded from final output.
- Users can complete selection without typing or speaking
  when interactive controls are supported.

## 6. Implementation Roadmap

### Phase 1 — Reliability

- Resolve BUG-002.
- Resolve BUG-003.
- Resolve BUG-004.
- IMP-001: Event count validation.
- IMP-002: Consistent interactive controls.

### Phase 2 — User Experience

- IMP-003: Event editing.
- IMP-004: Workflow navigation.
- IMP-007: Simplified messages.
- IMP-008: Compact schedule interface.
- IMP-010: Partial-selection indicators.
- IMP-014: Single-session workflow.
- IMP-015: Hierarchical selection.

### Phase 3 — Intelligent Extraction

- IMP-011: Appointment duration selector.
- IMP-012: Event title generation.
- IMP-013: Year estimation.

### Phase 4 — Output and Schedule Management

- IMP-005: Duplicate detection.
- IMP-006: Batch copying.
- IMP-009: Automated JSON validation.

Implementation order may be adjusted based on
dependencies and technical feasibility.

## 7. Backlog Status Definitions

| Status | Description |
|---|---|
| Proposed | Improvement identified but not formally approved |
| Accepted | Improvement approved for implementation |
| In Progress | Implementation started |
| Implemented | Implementation completed |
| Verified | Acceptance testing passed |
| Deferred | Implementation postponed |
| Rejected | Improvement will not be implemented |

## 8. Improvement Record Template

### IMP-XXX — Improvement Title

| Field | Details |
|---|---|
| Module | |
| Source | |
| Priority | |
| Related Defect | |
| Related Test Case | |
| Status | Proposed |

#### Current Problem

#### Proposed Requirements

#### Acceptance Criteria

#### Dependencies

#### Implementation Notes

#### Verification Results

## 9. Revision History

| Version | Date | Description |
|---|---|---|
| 0.1 | 2026-12-01 | Initial improvement backlog from functional testing |
