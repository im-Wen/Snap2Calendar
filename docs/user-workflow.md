
# Snap2Calendar - User Workflow

**Version:** 0.1  
**Status:** Draft

## 1. Overview

This document describes how users interact with Snap2Calendar, from uploading an image to generating calendar-ready event data.

The workflow is designed to minimize manual input while giving users full control over event selection, editing, and confirmation.

## 2. Main User Workflow

1. Upload an image.
2. Recognize and extract event information.
3. Validate extracted information.
4. Group events when applicable.
5. Select activities and sessions.
6. Review and edit selected events.
7. Select a target calendar.
8. Confirm the operation.
9. Generate structured calendar event data.
10. Reuse the extracted information or start a new operation.

```mermaid
flowchart TD
    A[Upload Image] --> B[AI Event Extraction]
    B --> C[Validate Information]
    C --> D{Multiple Events?}

    D -->|Yes| E[Group Events]
    E --> F[Select Activities and Sessions]

    D -->|No| G[Preview and Edit]
    F --> G

    G --> H[Select Target Calendar]
    H --> I{User Confirmation}

    I -->|Confirm| J[Generate Calendar Data]
    I -->|Edit| G
    I -->|Cancel| K[End Workflow]

    J --> L{Reuse Schedule?}
    L -->|Yes| F
    L -->|No| K
```

## 3. Detailed Workflow

### Step 1: Image Input

The user provides an image through:

- Taking a photo.
- Uploading an existing photo.
- Uploading a screenshot.

Supported input examples:

- Appointment confirmations.
- Monthly activity schedules.
- Weekly class schedules.
- School notices.
- Event posters.

If the image cannot be recognized, the system shall request a clearer image.

### Step 2: Event Extraction

The AI extracts available event information:

- Event title.
- Start date.
- End date.
- Start time.
- End time.
- Location.
- Notes.
- Recurrence information.
- Cancellation information.

The system shall not invent missing information.

### Step 3: Initial Validation

The system checks for:

- Missing dates or times.
- Invalid dates.
- Date and weekday inconsistencies.
- Uncertain information.
- Cancelled events.
- Past events.
- Recurrence exceptions.

Missing or uncertain information shall be clearly identified for user review.

### Step 4: Event Classification and Grouping

The system determines whether the input contains:

- A single event.
- Multiple independent events.
- A repeated activity.
- Multiple activities and schedules.

For multiple events, the system groups sessions by:

1. Activity name.
2. Day of the week.
3. Time slot.
4. Individual session date.

Example:

CanSkate
- Wednesday: 6:05 PM - 6:50 PM
  - October 7
  - October 14
  - October 21
  - October 28
- Friday: 6:05 PM - 6:50 PM
  - October 9
  - October 30

Cancelled sessions shall not be included in the default selection.

### Step 5: Event Selection

For a single event, the system proceeds directly to the event preview.

For multiple events, the user can:

- Select one or multiple activities.
- Select one or multiple weekly schedules.
- Select all valid sessions within a group.
- Select or deselect individual sessions.
- Clear the current selection.

The system shall display the total number of selected events.

### Step 6: Event Preview and Editing

The system displays the selected events before confirmation.

The user can edit:

- Event title.
- Date.
- Start time.
- End time.
- Location.
- Notes.

The system shall validate the information again after editing.

If required information remains unresolved, the system shall request clarification before generating the final output.

### Step 7: Calendar Selection

The system displays available target calendars.

Example calendars:

- Personal
- Child
- Family
- Work

The user selects one target calendar per batch.

The user can change the selected calendar before confirmation.

For the initial prototype, calendar names are manually configured.

Automatic retrieval of available calendars will be implemented during the calendar integration phase.

### Step 8: Confirmation

The system displays a final summary containing:

- Selected activities.
- Selected event dates.
- Event times.
- Target calendar.
- Total number of events.
- Validation warnings, if applicable.

The user can:

- Confirm.
- Go back and edit.
- Change the target calendar.
- Cancel the operation.

No final output shall be generated without user confirmation.

### Step 9: Calendar Data Generation

After confirmation, the system generates structured calendar event data.

The output shall contain the confirmed event information and the selected target calendar.

The initial AI Skill does not directly write events into Apple Calendar or Google Calendar.

Actual calendar integration will be implemented in a later development phase.

### Step 10: Reuse or Exit

After completing an operation, the user can:

- Reuse the recognized schedule.
- Select different activities.
- Select another target calendar.
- Start a new image recognition operation.
- Exit the workflow.

Reusing the recognized schedule shall not require uploading or processing the same image again.

## 4. User Scenarios

### US-001: Single Appointment

A user uploads a screenshot of a dental appointment.

1. The AI extracts appointment information.
2. The user reviews the event.
3. The user selects a calendar.
4. The user confirms.
5. The system generates one calendar event.

### US-002: Single Weekly Schedule

A parent uploads a monthly skating schedule.

1. The AI extracts and groups skating activities.
2. The parent selects CanSkate.
3. The parent selects Wednesday sessions.
4. The parent reviews four selected events.
5. The parent selects the child's calendar.
6. The parent confirms.
7. The system generates four calendar events.

### US-003: Multiple Weekly Schedules

A child attends CanSkate twice a week.

1. The parent uploads a monthly skating schedule.
2. The AI extracts and groups activities.
3. The parent selects Wednesday and Friday CanSkate.
4. The parent reviews six selected events.
5. The parent selects the child's calendar.
6. The parent confirms.
7. The system generates six calendar events.

### US-004: Multiple Children

A parent has two children attending different skating classes.

1. The parent uploads a skating schedule once.
2. The AI extracts and groups all activities.
3. The parent selects activities for the first child.
4. The parent selects the first child's calendar.
5. The parent confirms the first batch.
6. The parent reuses the recognized schedule.
7. The parent selects activities for the second child.
8. The parent selects the second child's calendar.
9. The parent confirms the second batch.

### US-005: Individual Session Exclusion

A child cannot attend one scheduled class.

1. The parent selects a weekly activity group.
2. All valid sessions are selected.
3. The parent deselects one individual date.
4. The system updates the selected event count.
5. The parent reviews and confirms the remaining events.

### US-006: Missing Information

A user uploads an event notice without a clear start time.

1. The AI extracts available information.
2. The system identifies the missing start time.
3. The user provides or corrects the information.
4. The system validates the updated event.
5. The workflow continues to confirmation.

## 5. Exception Handling

| Scenario | Expected Behavior |
|---|---|
| Unreadable image | Request a clearer image. |
| No events detected | Inform the user. |
| Missing required information | Request user clarification. |
| Missing optional information | Leave it empty and identify it when appropriate. |
| Conflicting dates and weekdays | Flag the inconsistency. |
| Cancelled session | Exclude it from the default selection. |
| Past event | Display a warning. |
| No event selected | Prevent confirmation. |
| No calendar selected | Prevent confirmation. |
| User cancels | End the operation without generating confirmed output. |

## 6. Design Principles

- Minimize manual input.
- Support flexible event selection.
- Keep the user in control.
- Avoid inventing missing information.
- Prevent unintended calendar entries.
- Reuse extracted information.
- Separate AI recognition from calendar integration.
- Support future application interfaces.

## 7. Revision History

| Version | Date | Description |
|---|---|---|
| 0.1 | 2026-12-01 | Initial user workflow specification. |



