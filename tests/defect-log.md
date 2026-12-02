# Snap2Calendar — Defect Log

## 1. Document Information

| Field | Details |
|---|---|
| Project | Snap2Calendar |
| Version | V0.1 |
| Created Date | 2026-12-01 |
| Testing Round | Round 1 |
| Test Environment | ChatGPT Project |

## 2. Defect Summary

| Defect ID | Description | Related Test | Severity | Status |
|---|---|---|---|---|
| BUG-001 | Reported incorrect October skating session count | FT-007 | N/A | Closed - Invalid |
| BUG-002 | Calendar configuration not loaded consistently | FT-036 | Major | Open |
| BUG-003 | Inconsistent interactive selection controls | FT-034 | Minor | Open |
| BUG-004 | Incorrect initial YMCA weekly time-slot count | FT-007 | Minor | Open |

## 3. Detailed Defect Records

### BUG-001 — October Skating Session Count

| Field | Details |
|---|---|
| Module | Event Extraction and Validation |
| Related Test Case | FT-007 |
| Test Data | TD-001 |
| Reported Date | 2026-12-01 |
| Severity | N/A |
| Status | Closed - Invalid |

#### Description

The total number of extracted sessions was initially
suspected to be incorrect.

#### Steps to Reproduce

1. Upload the October skating schedule.
2. Review the extracted activity groups.
3. Compare the reported session count with the
   individual group counts.

#### Expected Result

The reported total should match the sum of the
extracted activity group counts.

#### Actual Result

The system reported 51 sessions.

The extracted group counts also added up to 51.

#### Resolution

No internal counting discrepancy was identified.
The original defect report was withdrawn.

#### Notes

This resolution confirms internal count consistency
only. Full extraction accuracy against the original
image has not been independently verified.

---

### BUG-002 — Calendar Configuration Not Loaded Consistently

| Field | Details |
|---|---|
| Module | Calendar Configuration |
| Related Test Case | FT-036 |
| Test Data | TD-001, TD-002 |
| Reported Date | 2026-12-01 |
| Severity | Major |
| Priority | High |
| Status | Open |
| Reproducibility | Intermittent |

#### Description

The system did not retrieve the available calendar list
from user-config.json during the first event batch.

#### Preconditions

- user-config.json is uploaded to the project.
- The configuration contains available calendar names.
- The user has selected and reviewed events.

#### Steps to Reproduce

1. Start a new conversation in the project.
2. Upload a valid schedule image.
3. Select one or more activities.
4. Proceed to calendar selection.
5. Observe how the calendar list is retrieved.

#### Expected Result

- The system retrieves the configured calendar list.
- Excluded calendars are filtered out.
- No calendar is automatically selected.
- The user is not required to enter calendar names
  manually when configuration is accessible.

#### Actual Result

During the first batch, the system reported that no
calendar configuration was available.

The user was asked to manually provide calendar names.

The configuration became accessible in subsequent
interactions and the complete calendar list was displayed.

#### Impact

- Unnecessary user interaction.
- Potentially incomplete calendar options.
- Inconsistent user experience.

#### Root Cause

Not confirmed.

Possible contributing factors include inconsistent
access to uploaded project files or insufficient
configuration retrieval instructions.

#### Suggested Fix

- Explicitly check user-config.json before requesting
  manual calendar configuration.
- Retry configuration retrieval when appropriate.
- Distinguish between missing configuration and
  inaccessible configuration.
- Request manual input only when no usable configuration
  can be retrieved.

#### Retest Criteria

- Calendar configuration is loaded in fresh conversations.
- All permitted calendars are displayed correctly.
- Excluded calendars are not displayed.
- No unnecessary manual configuration is requested.
- Only one calendar can be selected.

---

### BUG-003 — Inconsistent Interactive Selection Controls

| Field | Details |
|---|---|
| Module | User Interface |
| Related Test Case | FT-034 |
| Test Data | TD-001, TD-002, TD-009 |
| Reported Date | 2026-12-01 |
| Severity | Minor |
| Priority | High |
| Status | Open |
| Reproducibility | Intermittent |

#### Description

Interactive selection controls were not consistently
provided throughout the event selection workflow.

#### Steps to Reproduce

1. Upload a schedule containing multiple activities.
2. Review the activity selection interface.
3. Select multiple activity groups.
4. Review individual session selection.
5. Repeat the process with another complex schedule.

#### Expected Result

When supported by the platform, the system should
provide interactive controls for:

- Activity selection.
- Multiple activity selection.
- Individual session selection.
- Session deselection.
- Selected event count updates.
- Workflow navigation.

Text-based selection should remain available as a
fallback when interactive controls are unavailable.

#### Actual Result

- The first skating batch used text-based activity IDs.
- The second skating batch displayed interactive
  checkboxes.
- Later schedules returned to text-based selection.
- The YMCA schedule required additional text or voice
  interaction to select individual dates.

#### Impact

- Inconsistent user experience.
- Increased manual input.
- More interaction required for complex schedules.
- Reduced usability on mobile devices.

#### Root Cause

Not confirmed.

The observed behaviour may be related to inconsistent
interface generation or platform limitations.

#### Suggested Fix

- Define consistent interface requirements.
- Prefer checkboxes for multiple selections.
- Prefer radio buttons for single calendar selection.
- Provide buttons for common workflow actions.
- Use text-based selection only as a fallback.

#### Related Improvements

- IMP-002: Consistent interactive selection controls.
- IMP-008: Compact complex schedule interface.
- IMP-010: Partial-selection indicators.
- IMP-015: Hierarchical activity and session selection.

#### Retest Criteria

- Interactive controls are provided when supported.
- Multiple activities can be selected.
- Individual sessions can be selected and deselected.
- The selected event count updates correctly.
- Selection data is retained when continuing.
- Text-based fallback remains functional.

#### Notes

The V0.1 specification permits text-based fallback.
Therefore, this record represents an observed usability
issue rather than an unconditional functional violation.

---

### BUG-004 — Incorrect YMCA Weekly Time-Slot Count

| Field | Details |
|---|---|
| Module | Event Extraction and Validation |
| Related Test Case | FT-007 |
| Test Data | TD-009 |
| Reported Date | 2026-12-01 |
| Severity | Minor |
| Priority | High |
| Status | Open |
| Reproducibility | Not yet determined |

#### Description

The system initially reported an incorrect number
of weekly activity time slots.

#### Steps to Reproduce

1. Upload the YMCA Youth Programs schedule.
2. Review the initial extraction summary.
3. Count the extracted weekly activity time slots.
4. Compare the calculated count with the reported count.

#### Expected Result

The reported weekly time-slot count should match
the number of extracted time-slot records.

The total should be validated before being displayed.

#### Actual Result

The initial extraction summary reported 45 weekly
activity time slots.

The detailed extraction contained:

| Weekday | Extracted Time Slots |
|---|---:|
| Monday | 9 |
| Tuesday | 6 |
| Wednesday | 7 |
| Thursday | 11 |
| Friday | 5 |
| Saturday | 8 |
| Sunday | 3 |
| Total | 49 |

The system subsequently corrected the reported count
to 49.

The corrected total of 49 time slots over eight weeks
resulted in 392 potential individual sessions, before
cancellations or schedule exceptions.

#### Impact

- Incorrect extraction summary.
- Reduced confidence in extraction accuracy.
- Potential inconsistency in subsequent calculations.

#### Root Cause

Not confirmed.

The initial count appears to have been reported
without first reconciling it with the detailed
extracted records.

#### Suggested Fix

- Calculate totals from extracted records.
- Cross-check summary counts against detailed records.
- Distinguish weekly time slots from individual sessions.
- Recalculate counts after selection, cancellation,
  and editing operations.

#### Retest Criteria

- Reported weekly time-slot count matches the
  extracted records.
- Individual session counts respect schedule boundaries.
- Cancelled sessions are excluded when applicable.
- Selected event counts match selected records.
- Final JSON event_count matches the events array.

#### Notes

The corrected count of 49 is consistent with the
displayed extraction table.

Complete accuracy against the original YMCA image
still requires independent verification.

## 4. Defect Status Definitions

| Status | Description |
|---|---|
| Open | Defect identified and awaiting investigation or resolution |
| In Progress | Defect is being investigated or fixed |
| Fixed | A fix has been implemented |
| Retest | Defect is awaiting verification |
| Reopened | Defect remains after retesting |
| Closed | Fix has been verified successfully |
| Closed - Invalid | Reported issue was not confirmed as a defect |
| Deferred | Resolution has been postponed |

## 5. Defect Severity Definitions

| Severity | Description |
|---|---|
| Critical | Prevents completion of the core workflow or causes serious data errors |
| Major | Significant functional failure |
| Minor | Limited functional impact |
| Cosmetic | Presentation or visual issue |

## 6. Defect Lifecycle

```mermaid
flowchart TD
    A[Open] --> B[In Progress]
    B --> C[Fixed]
    C --> D[Retest]
    D --> E{Test Passed?}
    E -->|Yes| F[Closed]
    E -->|No| G[Reopened]
    G --> B
    A --> H[Closed - Invalid]
    A --> I[Deferred]
```

## 7. Defect Record Template

### BUG-XXX — Defect Title

| Field | Details |
|---|---|
| Module | |
| Related Test Case | |
| Test Data | |
| Reported Date | |
| Severity | |
| Priority | |
| Status | Open |
| Reproducibility | |

#### Description

#### Preconditions

#### Steps to Reproduce

1.
2.
3.

#### Expected Result

#### Actual Result

#### Impact

#### Root Cause

#### Suggested Fix

#### Retest Criteria

#### Retest Results

#### Notes

## 8. Current Defect Statistics

| Status | Count |
|---|---:|
| Open | 3 |
| Fixed | 0 |
| Closed | 0 |
| Closed - Invalid | 1 |
| Total Records | 4 |

## 9. Revision History

| Version | Date | Description |
|---|---|---|
| 0.1 | 2026-12-01 | Initial defect records from V0.1 functional testing |
