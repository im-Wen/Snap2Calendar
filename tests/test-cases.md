
# Snap2Calendar - Test Case Specification

**Version:** 0.1  
**Status:** Draft

## 1. Test Objectives

The purpose of testing is to verify that Snap2Calendar can accurately extract, organize, validate, and generate structured calendar event data from user-provided images.

Testing shall also verify that users can select, edit, and confirm events before generating the final output.

## 2. Test Scope

### In Scope

- Image recognition
- Event extraction
- Date and time validation
- Event grouping
- Multiple event selection
- Individual session selection
- Cancellation handling
- Calendar selection
- Event editing
- User confirmation
- JSON output validation
- Schedule reuse
- Error handling

### Out of Scope

- Actual Apple Calendar integration
- Actual Google Calendar integration
- User authentication
- Database testing
- Standalone application testing

## 3. Test Environment

| Component | Environment |
|---|---|
| AI Platform | ChatGPT |
| AI Instructions | SKILL.md |
| Input | Photos, screenshots, and text |
| Output | JSON |
| Validation | JSON Schema and manual verification |
| Source Control | GitHub |
| Default Test Time Zone | America/Toronto |

## 4. Test Status Definitions

| Status | Description |
|---|---|
| Not Run | The test has not been executed. |
| Pass | The actual result matches the expected result. |
| Fail | The actual result does not match the expected result. |
| Blocked | The test cannot be executed because of a dependency or limitation. |

## 5. Functional Test Cases

### 5.1 Input and Event Extraction

| Test ID | Requirement | Test Scenario | Expected Result | Status |
|---|---|---|---|---|
| TC-001 | FR-001, FR-002 | Upload a single appointment screenshot. | One event is correctly extracted. | Not Run |
| TC-002 | FR-002, FR-003 | Upload a monthly skating schedule. | All readable activities and sessions are extracted. | Not Run |
| TC-003 | FR-003 | Upload a weekly class schedule. | Weekly activities are correctly identified. | Not Run |
| TC-004 | FR-004 | Upload an event containing a title, date, time, location, and notes. | All available fields are correctly extracted. | Not Run |
| TC-005 | FR-005 | Upload a notice containing a repeated activity. | The recurrence pattern is identified. | Not Run |
| TC-006 | FR-006 | Upload a schedule containing cancelled sessions. | Cancelled sessions are identified. | Not Run |

### 5.2 Event Grouping and Selection

| Test ID | Requirement | Test Scenario | Expected Result | Status |
|---|---|---|---|---|
| TC-007 | FR-007 | Upload a schedule containing multiple activities. | Events are grouped by activity name. | Not Run |
| TC-008 | FR-008 | Upload an activity with different weekdays and time slots. | Sessions are grouped by weekday and time slot. | Not Run |
| TC-009 | FR-009 | Select multiple activities. | Sessions from all selected activities are included. | Not Run |
| TC-010 | FR-010 | Select Wednesday and Friday CanSkate. | Six valid sessions are selected in the October 2026 test schedule. | Not Run |
| TC-011 | FR-011 | Deselect one individual session. | The selected session is removed. | Not Run |
| TC-012 | FR-012 | Select Wednesday CanSkate. | All four valid Wednesday sessions are selected. | Not Run |
| TC-013 | FR-013 | Select and deselect sessions. | The total event count updates correctly. | Not Run |

### 5.3 Calendar Selection

| Test ID | Requirement | Test Scenario | Expected Result | Status |
|---|---|---|---|---|
| TC-014 | FR-014 | Provide a configured calendar list. | Available calendar names are displayed. | Not Run |
| TC-015 | FR-015 | Attempt to select two target calendars. | Only one target calendar is allowed per batch. | Not Run |
| TC-016 | FR-016 | Change the target calendar before confirmation. | The selected target calendar is updated. | Not Run |
| TC-017 | FR-017 | Reuse an extracted schedule for another child. | The schedule can be reused without uploading the image again. | Not Run |

### 5.4 Date and Time Validation

| Test ID | Requirement | Test Scenario | Expected Result | Status |
|---|---|---|---|---|
| TC-018 | FR-018 | Provide a valid event date and time. | The event passes validation. | Not Run |
| TC-019 | FR-018 | Provide February 30 as an event date. | The invalid date is identified. | Not Run |
| TC-020 | FR-019 | Provide a date that does not match the stated weekday. | The inconsistency is flagged. | Not Run |
| TC-021 | FR-020 | Upload an event without a year. | The missing year is identified for confirmation. | Not Run |
| TC-022 | FR-020 | Upload an event without a start time. | The system requests clarification. | Not Run |
| TC-023 | FR-020 | Upload a timed event without an end time. | The missing end time is identified. | Not Run |
| TC-024 | FR-021 | Upload a schedule containing past events. | A past-event warning is displayed. | Not Run |
| TC-025 | FR-023 | Upload an event without a location. | The location remains empty. | Not Run |
| TC-026 | FR-018 | Provide an end time earlier than the start time on the same date. | The invalid time range is identified. | Not Run |
| TC-027 | FR-018 | Provide an event that ends after midnight. | The next-day end date is correctly handled. | Not Run |

### 5.5 Cancellation and Recurrence

| Test ID | Requirement | Test Scenario | Expected Result | Status |
|---|---|---|---|---|
| TC-028 | FR-022 | Select a schedule containing cancelled classes. | Cancelled sessions are excluded. | Not Run |
| TC-029 | FR-024 | Upload a monthly recurring schedule. | No events are generated outside the confirmed month. | Not Run |
| TC-030 | FR-024 | Upload a weekly schedule without an end date. | The recurrence boundary is requested before generating events. | Not Run |

### 5.6 Event Preview and Confirmation

| Test ID | Requirement | Test Scenario | Expected Result | Status |
|---|---|---|---|---|
| TC-031 | FR-025 | Select multiple events. | All selected events are displayed in the preview. | Not Run |
| TC-032 | FR-026 | Edit an event title. | The updated title appears in the preview and final output. | Not Run |
| TC-033 | FR-026 | Edit an event time. | The updated time is validated. | Not Run |
| TC-034 | FR-027 | Confirm selected events. | Finalized JSON data is generated. | Not Run |
| TC-035 | FR-027 | Cancel before confirmation. | No finalized output is generated. | Not Run |
| TC-036 | FR-027 | Attempt confirmation without selecting events. | Confirmation is prevented. | Not Run |
| TC-037 | FR-027 | Attempt confirmation without selecting a calendar. | Calendar selection is requested. | Not Run |

### 5.7 JSON Output Validation

| Test ID | Requirement | Test Scenario | Expected Result | Status |
|---|---|---|---|---|
| TC-038 | FR-028 | Generate JSON for a valid event batch. | Output passes JSON Schema validation. | Not Run |
| TC-039 | FR-028 | Generate JSON with multiple events. | event_count matches the number of events. | Not Run |
| TC-040 | FR-028 | Validate JSON with a missing required field. | Validation fails. | Not Run |
| TC-041 | FR-028 | Validate a start time of 25:00. | Validation fails. | Not Run |
| TC-042 | FR-028 | Validate an all-day event with null start and end times. | Validation passes. | Not Run |
| TC-043 | FR-028 | Validate a timed event with a null start time. | Validation fails. | Not Run |
| TC-044 | FR-028 | Validate an event with a null location. | Validation passes. | Not Run |
| TC-045 | FR-028 | Validate an event with cancelled status. | Validation fails. | Not Run |
| TC-046 | FR-029 | Generate confirmed event data without calendar integration. | The system reports data generation without claiming calendar creation. | Not Run |

### 5.8 Error Handling

| Test ID | Requirement | Test Scenario | Expected Result | Status |
|---|---|---|---|---|
| TC-047 | FR-001, FR-020 | Upload a blurry or unreadable image. | The system requests a clearer image. | Not Run |
| TC-048 | FR-002 | Upload an image without event information. | The system reports that no events were detected. | Not Run |
| TC-049 | FR-023 | Upload an image containing incomplete information. | Missing information is not invented. | Not Run |

## 6. Detailed Test Case Example

### TC-012: Select Wednesday CanSkate Sessions

**Requirement:** FR-012

**Priority:** High

**Preconditions:**

- The October 2026 skating schedule is available.
- The AI Skill is configured.
- The calendar list contains a test calendar named Child.
- Past events are permitted for testing purposes.

**Test Steps:**

1. Upload the October 2026 skating schedule.
2. Verify that CanSkate is identified.
3. Select Wednesday CanSkate.
4. Verify the selected time slot.
5. Review the individual session dates.
6. Verify the total event count.
7. Select the Child calendar.
8. Confirm the selected events.
9. Review the generated JSON.

**Expected Result:**

| Date | Start Time | End Time |
|---|---|---|
| 2026-10-07 | 18:05 | 18:50 |
| 2026-10-14 | 18:05 | 18:50 |
| 2026-10-21 | 18:05 | 18:50 |
| 2026-10-28 | 18:05 | 18:50 |

- Event title: CanSkate
- Target calendar: Child
- Total events: 4
- Time zone: America/Toronto
- No unrelated activities are included.
- No additional dates are generated.
- A past-event warning is displayed.
- JSON output follows the defined schema.
- No actual calendar creation is claimed.

**Actual Result:** Pending

**Status:** Not Run

## 7. Test Execution Summary

| Category | Total | Pass | Fail | Blocked | Not Run |
|---|---:|---:|---:|---:|---:|
| Input and Event Extraction | 6 | 0 | 0 | 0 | 6 |
| Event Grouping and Selection | 7 | 0 | 0 | 0 | 7 |
| Calendar Selection | 4 | 0 | 0 | 0 | 4 |
| Date and Time Validation | 10 | 0 | 0 | 0 | 10 |
| Cancellation and Recurrence | 3 | 0 | 0 | 0 | 3 |
| Event Preview and Confirmation | 7 | 0 | 0 | 0 | 7 |
| JSON Output Validation | 9 | 0 | 0 | 0 | 9 |
| Error Handling | 3 | 0 | 0 | 0 | 3 |
| Total | 49 | 0 | 0 | 0 | 49 |

## 8. Defect Tracking

Identified defects will be recorded using GitHub Issues.

Each defect report should include:

- Defect title
- Related test case ID
- Test environment
- Preconditions
- Steps to reproduce
- Expected result
- Actual result
- Severity
- Supporting screenshots or output
- Current status

## 9. Test Completion Criteria

- All high-priority test cases have been executed.
- All functional requirements have been evaluated.
- No unresolved critical defects remain.
- Confirmed JSON output passes schema validation.
- Known limitations are documented.

## 10. Revision History

| Version | Date | Description |
|---|---|---|
| 0.1 | 2026-12-01 | Initial test case specification. |
