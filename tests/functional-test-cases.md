# Snap2Calendar — Test Plan

## 1. Document Information

| Field | Details |
|---|---|
| Project | Snap2Calendar |
| Version | V0.1 |
| Document | Test Plan |
| Created Date | 2026-12-01 |
| Testing Type | Functional Testing |
| Testing Method | Manual Testing |
| Test Environment | ChatGPT Project |

## 2. Introduction

Snap2Calendar is an AI-powered calendar assistant designed
to convert photos, screenshots, documents, and other
unstructured event information into structured calendar
event data.

This test plan defines the testing scope, objectives,
strategy, test environment, and acceptance criteria
for the V0.1 prototype.

## 3. Test Objectives

- Verify the accuracy of event extraction.
- Verify date and time validation.
- Verify event classification and grouping.
- Verify single and multiple event selection.
- Verify event review and editing.
- Verify calendar selection.
- Verify user confirmation.
- Verify structured JSON output.
- Verify schedule reuse.
- Evaluate usability and error handling.

## 4. Test Scope

### 4.1 In Scope

- Image and text recognition
- Single event extraction
- Multiple event extraction
- Monthly schedule extraction
- Multi-month schedule extraction
- Repeated activity processing
- Event classification and grouping
- Date and weekday validation
- Missing information detection
- Cancellation handling
- Past-event warnings
- Activity and session selection
- Event editing
- Calendar configuration
- Target calendar selection
- User confirmation
- JSON generation
- Schedule reuse
- Error handling
- User interface and interaction

### 4.2 Out of Scope

- Direct Apple Calendar integration
- Direct Google Calendar integration
- ICS file generation
- Calendar synchronization
- External API integration
- Automated regression testing
- Performance and load testing
- Production security testing

## 5. Reference Documents

- Project Instructions
- SKILL.md
- calendar-event.json
- user-config.json
- User workflow documentation

## 6. Test Environment

| Component | Description |
|---|---|
| Platform | ChatGPT Project |
| Prototype Version | V0.1 |
| Time Zone | America/Toronto |
| Calendar Configuration | user-config.json |
| Output Schema | calendar-event.json |
| Test Calendar | tester |
| Testing Method | Manual interaction |
| Documentation | GitHub |

## 7. Testing Strategy

### 7.1 Positive Testing

Verify that the system processes valid inputs and
completes the expected workflow.

Examples:

- Single appointment
- Single event poster
- Multiple events
- Monthly activity schedule
- Complex multi-month schedule
- Multiple activity selection
- Individual session selection
- Event review and confirmation

### 7.2 Negative Testing

Verify that the system handles invalid inputs and
unexpected user actions correctly.

Examples:

- Image without event information
- Unreadable image
- Invalid activity selection
- Missing required information
- Conflicting dates and weekdays
- No selected events
- No selected calendar

### 7.3 Boundary and Exception Testing

Verify special scheduling conditions.

Examples:

- Missing year
- Missing AM/PM
- Missing end time
- Schedule start and end boundaries
- Cancelled sessions
- Past events
- All-day events
- Events crossing midnight
- Daylight saving time changes

### 7.4 Usability Testing

Evaluate whether users can complete the workflow
efficiently and easily.

Focus areas:

- Clear presentation of extracted information
- Interactive selection controls
- Multiple selection support
- Individual session selection
- Event editing
- Clear validation warnings
- Minimum unnecessary user interaction
- Clear workflow navigation

### 7.5 Regression Testing

Repeat relevant test cases after defects are fixed
or project instructions are updated.

Verify that existing functionality continues to work.

## 8. Test Data

| ID | Test Data | Category |
|---|---|---|
| TD-001 | October skating calendar | Monthly schedule |
| TD-002 | Reused skating calendar | Schedule reuse |
| TD-003 | Doctor's appointment card | Single appointment |
| TD-004 | Browser screenshot | Invalid event input |
| TD-005 | Chinese desktop wallpaper | Invalid event input |
| TD-006 | Halloween event poster | Single event |
| TD-007 | Youth Drumming Circle poster | Multiple events |
| TD-008 | Public skating schedule | Repeated schedule |
| TD-009 | YMCA Youth Programs schedule | Complex multi-month schedule |

Personal information in test images must be removed
or anonymized before publication in a public repository.

## 9. Entry Criteria

Testing may begin when:

- V0.1 requirements are defined.
- The event extraction workflow is available.
- SKILL.md is available.
- The calendar event schema is available.
- The user configuration is available.
- Representative test data is prepared.

## 10. Exit Criteria

The initial testing round may be completed when:

- Representative input categories have been tested.
- Core user workflows have been exercised.
- Actual test results are documented.
- Identified defects are recorded.
- Untested scenarios are documented.
- Improvement suggestions are recorded.

V0.1 may be considered stable when:

- All critical functional requirements pass.
- No critical or major defects remain unresolved.
- Generated JSON conforms to the required schema.
- Confirmed event counts are accurate.
- Required regression tests pass.

Completion of the initial testing round does not
automatically indicate production readiness.

## 11. Test Result Classification

| Status | Description |
|---|---|
| Pass | Actual result matches the expected result |
| Fail | Actual result differs from the expected result |
| Partial | Functionality is only partially verified |
| Blocked | Testing cannot proceed due to a dependency or issue |
| Not Run | Test case has not been executed |

## 12. Defect Severity

| Severity | Description |
|---|---|
| Critical | Prevents completion of the core workflow or causes serious data errors |
| Major | Significant functional failure |
| Minor | Limited functional impact |
| Cosmetic | Presentation or visual issue |

## 13. Test Deliverables

- test-plan.md
- functional-test-cases.md
- test-results-v0.1.md
- defect-log.md
- improvement-backlog.md

## 14. Risks and Limitations

- AI-generated results may vary between conversations.
- Interactive controls may not be consistently available.
- Uploaded configuration files may not always be accessible.
- Image quality may affect extraction accuracy.
- Manual validation may overlook errors.
- Direct calendar integration is not implemented.
- Automated schema validation is not yet available.

## 15. Revision History

| Version | Date | Description |
|---|---|---|
| 0.1 | 2026-12-01 | Initial functional test plan |
