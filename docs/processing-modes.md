# Snap2Calendar — Adaptive Processing Modes

## 1. Document Information

| Field | Details |
|---|---|
| Project | Snap2Calendar |
| Version | V0.1 |
| Created Date | 2026-12-01 |
| Document Status | Accepted Design |

## 2. Design Objective

Snap2Calendar should adapt its workflow according to
the type of schedule and the user's attendance intention.

The system should minimize user interaction and avoid
unnecessary confirmation steps.

Core product principle:

Snap. Select. Confirm.

## 3. User Experience Principles

- Automatically recognize the schedule type.
- Select an appropriate processing mode.
- Minimize the number of screens.
- Prefer interactive controls over text input.
- Support inline editing.
- Suggest reasonable values for missing information.
- Avoid repeated questions.
- Require only one final confirmation per batch.
- Keep users in control of their calendar entries.
- Allow users to change the processing mode when needed.

## 4. Processing Modes

| Mode | Name | Primary Purpose |
|---|---|---|
| A | Simple Event Mode | Add one or several specific events |
| B | Registered Program Mode | Add regular program sessions |
| C | Flexible Activity Mode | Add individually selected sessions |

All three modes share the same extraction, validation,
calendar selection, and structured output components.

## 5. Mode A — Simple Event Mode

### 5.1 Supported Inputs

- Appointment cards
- Event posters
- Invitations
- School notices
- Posters containing several specific event dates

### 5.2 Selection Rules

For a single event:

- Display the extracted event directly.
- Skip unnecessary activity selection.
- Allow inline editing.

For multiple events:

- Display a simple event list.
- Provide individual event checkboxes.
- Support multiple selections.

### 5.3 Workflow

Upload
→ Extract
→ Review or select events
→ Select calendar
→ Confirm

### 5.4 Interface Requirements

Where practical, display the following on one screen:

- Event title
- Date
- Start time
- End time or duration
- Location
- Notes
- Calendar selection
- Relevant warnings
- Final confirmation button

### 5.5 User Experience Target

One screen after extraction under normal conditions.

## 6. Mode B — Registered Program Mode

### 6.1 Supported Inputs

- Skating lesson schedules
- Swimming lesson schedules
- Gymnastics programs
- Music lessons
- Registered weekly activities
- Seasonal registered programs

### 6.2 User Intention

The user normally intends to attend every valid session
of a selected registered program.

### 6.3 Selection Rules

Group activities by:

1. Activity or program name.
2. Level or age group when applicable.
3. Weekday.
4. Time slot.
5. Individual session date.

Selecting a program group automatically selects
all valid sessions within that group.

Allow users to:

- Select multiple program groups.
- Select multiple weekdays.
- Deselect individual sessions.
- Edit selected event information.

Cancelled sessions must not be included.

### 6.4 Workflow

Upload
→ Extract
→ Select program groups
→ Review selected sessions and select calendar
→ Confirm

### 6.5 User Experience Target

Maximum two screens after extraction under
normal conditions.

## 7. Mode C — Flexible Activity Mode

### 7.1 Supported Inputs

- YMCA drop-in schedules
- Public skating schedules
- Recreation centre timetables
- Library activity schedules
- Community drop-in programs

### 7.2 User Intention

The user may attend selected sessions occasionally,
rather than attending every available session.

### 7.3 Selection Rules

Group activities by:

1. Activity name.
2. Weekday.
3. Time slot.
4. Age group when applicable.
5. Month.
6. Individual session date.

Selecting an activity displays its available sessions.

Individual sessions remain unselected by default.

Allow users to:

- Expand and collapse activity groups.
- Select individual dates.
- Select dates from multiple activities.
- Select all sessions within a group.
- Deselect all sessions within a group.
- View partial-selection indicators.
- View the current selected event count.

Cancelled sessions must not be selectable.

### 7.4 Workflow

Upload
→ Extract
→ Select activities and individual dates
→ Review selected events and select calendar
→ Confirm

### 7.5 User Experience Target

Maximum two screens after extraction under
normal conditions.

## 8. Automatic Mode Classification

| Input Characteristics | Recommended Mode |
|---|---|
| Single appointment | Mode A |
| Single event poster | Mode A |
| Poster with several specific dates | Mode A |
| Registered weekly program | Mode B |
| Registered seasonal program | Mode B |
| Drop-in activity schedule | Mode C |
| Public recreation timetable | Mode C |

Schedule duration alone must not determine
the processing mode.

For example:

- A three-month registered program uses Mode B.
- A one-month drop-in schedule uses Mode C.

Classification should consider:

- Registration requirements.
- Attendance expectations.
- Schedule structure.
- Explicit session dates.
- Recurrence patterns.
- User instructions.

When the attendance pattern is unclear,
allow the user to switch between selecting
all sessions and selecting individual dates.

## 9. Mixed Schedules

A schedule may contain both registered programs
and drop-in activities.

The system should support different selection
behaviour at the activity-group level.

Registered activities:

- Selecting the group selects all valid sessions.

Drop-in activities:

- Selecting the group displays available sessions.
- Individual dates remain unselected by default.

Both activity types may be included in the same batch.

## 10. Smart Defaults and Inline Editing

### 10.1 Missing Year

- Suggest the most likely year when possible.
- Consider dates, weekdays, and source context.
- Clearly identify the suggested year.
- Allow the user to accept or modify it.

### 10.2 Missing Appointment Duration

- Suggest a default duration of 30 minutes.
- Provide preset and custom duration options.
- Automatically calculate the end time.
- Preserve explicit source end times.

### 10.3 Missing AM/PM

- Suggest a value only when supported by context.
- Provide an editable AM/PM selection.
- Require unresolved time information to be corrected
  before final confirmation.

### 10.4 Event Titles

Generate concise and meaningful event titles
using available source information.

Include relevant participant, provider,
activity, or program information when appropriate.

Do not invent missing information.

## 11. Single Final Confirmation

Only one final confirmation is required per batch.

The following actions are not separate confirmations:

- Selecting an activity.
- Selecting an individual date.
- Editing event information.
- Accepting a suggested duration.
- Selecting or editing a suggested year.
- Selecting a target calendar.

Calendar selection and final event review should
be combined on the same screen where practical.

The final confirmation must cover:

- Selected events.
- Event dates and times.
- Target calendar.
- Total selected event count.
- Relevant validation warnings.
- Any suggested values accepted by the user.

Required information must be complete before
final confirmation is enabled.

## 12. Common System Architecture

```mermaid
flowchart TD
    A[Upload Image or Document] --> B[Event Extraction]
    B --> C[Validation and Classification]
    C --> D[Simple Event Mode]
    C --> E[Registered Program Mode]
    C --> F[Flexible Activity Mode]
    D --> G[Review and Edit]
    E --> G
    F --> G
    G --> H[Select Target Calendar]
    H --> I[Single Final Confirmation]
    I --> J[Generate JSON]
    J --> K[Finish or Reuse Schedule]
