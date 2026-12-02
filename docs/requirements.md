
# Snap2Calendar - Requirements Specification

**Version:** 0.1  
**Status:** Draft

## 1. Project Purpose

Snap2Calendar is an AI-powered calendar assistant that converts photos, screenshots, and schedule documents into structured calendar events.

The goal is to reduce manual calendar entry and help users organize their schedules efficiently.

## 2. Project Scope

### In Scope

- Image and screenshot recognition.
- Single and multiple event extraction.
- Event grouping and filtering.
- Multiple activity and schedule selections.
- Individual session selection.
- Calendar selection.
- Event preview and editing.
- Date and time validation.
- Cancellation and exception handling.
- Structured calendar data generation.

### Out of Scope for the Initial AI Skill

- Direct calendar integration.
- User account management.
- Database management.
- Standalone mobile application.
- Automatic background synchronization.

## 3. User Workflow

1. Upload a photo or screenshot.
2. Recognize and extract event information.
3. Group events by activity, weekday, and time.
4. Select one or multiple activities and schedules.
5. Select or deselect individual sessions.
6. Review and edit selected events.
7. Select a target calendar.
8. Confirm the selected events.
9. Generate structured calendar event data.
10. Reuse the extracted schedule if needed.

## 4. Functional Requirements

### 4.1 Input and Event Extraction

| ID | Requirement |
|---|---|
| FR-001 | The system shall accept photos and screenshots as input. |
| FR-002 | The system shall extract single or multiple events from an image. |
| FR-003 | The system shall recognize daily, weekly, and monthly schedules. |
| FR-004 | The system shall extract event titles, dates, start times, end times, locations, and notes when available. |
| FR-005 | The system shall recognize recurring events. |
| FR-006 | The system shall identify cancellations and schedule exceptions. |

### 4.2 Event Grouping and Selection

| ID | Requirement |
|---|---|
| FR-007 | The system shall group events by activity name. |
| FR-008 | The system shall group sessions by weekday and time slot. |
| FR-009 | The system shall support multiple activity selections. |
| FR-010 | The system shall support multiple weekday and time-slot selections. |
| FR-011 | The system shall support individual session selection and deselection. |
| FR-012 | Selecting a schedule group shall select all valid sessions within that group. |
| FR-013 | The system shall display the total number of selected events. |

### 4.3 Calendar Selection

| ID | Requirement |
|---|---|
| FR-014 | The system shall display available target calendars. |
| FR-015 | The system shall allow only one target calendar per batch. |
| FR-016 | The system shall allow users to change the target calendar before confirmation. |
| FR-017 | The system shall allow users to reuse extracted schedule data for another calendar without uploading the image again. |

### 4.4 Event Validation

| ID | Requirement |
|---|---|
| FR-018 | The system shall validate extracted dates and times. |
| FR-019 | The system shall detect inconsistencies between dates and weekdays. |
| FR-020 | The system shall identify missing or uncertain information. |
| FR-021 | The system shall warn users about past events. |
| FR-022 | The system shall exclude cancelled sessions from the default selection. |
| FR-023 | The system shall not invent missing event information. |
| FR-024 | The system shall prevent unintended recurring events. |

### 4.5 Event Preview and Output

| ID | Requirement |
|---|---|
| FR-025 | The system shall display selected events before confirmation. |
| FR-026 | The system shall allow users to edit extracted event information. |
| FR-027 | The system shall require user confirmation before finalizing events. |
| FR-028 | The system shall generate structured calendar event data. |
| FR-029 | The system shall clearly report the result of each operation. |

## 5. Non-functional Requirements

| ID | Category | Requirement |
|---|---|---|
| NFR-001 | Usability | The interface should be simple and easy to understand. |
| NFR-002 | Accuracy | Extracted information should accurately reflect the original input. |
| NFR-003 | Performance | The system should minimize unnecessary image processing. |
| NFR-004 | Privacy | Personal information should be protected. |
| NFR-005 | Maintainability | System components should be modular and easy to update. |
| NFR-006 | Extensibility | The system should support future calendar providers and application interfaces. |
| NFR-007 | Reliability | The system should clearly identify recognition failures and uncertain information. |

## 6. Acceptance Criteria

The initial AI Skill is considered successful when:

- [ ] Users can upload a schedule image.
- [ ] The system can extract multiple events.
- [ ] Events are correctly grouped by activity, weekday, and time.
- [ ] Users can select multiple activities and schedules.
- [ ] Users can select or deselect individual sessions.
- [ ] Cancelled sessions are excluded from the default selection.
- [ ] Users can select one target calendar per batch.
- [ ] Users can review and edit event information.
- [ ] Missing or uncertain information is clearly identified.
- [ ] Structured calendar event data is generated correctly.
- [ ] Extracted schedules can be reused for another calendar.

## 7. Future Requirements

- Apple Calendar integration through Apple Shortcuts.
- Automatic retrieval of available calendars.
- Google Calendar integration.
- Duplicate event detection against existing calendars.
- Calendar conflict detection.
- Automatic calendar recommendations.
- Multilingual support.
- Event update and cancellation management.
- Standalone mobile application.

## 8. Revision History

| Version | Date | Description |
|---|---|---|
| 0.1 | 2026-12-01 | Initial requirements specification. |

