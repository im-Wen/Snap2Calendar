# Snap2Calendar — V0.1 Functional Test Results

## 1. Document Information

| Field | Details |
|---|---|
| Project | Snap2Calendar |
| Version | V0.1 |
| Execution Date | 2026-12-01 |
| Test Environment | ChatGPT Project |
| Testing Method | Manual Functional Testing |
| Testing Round | Round 1 |
| Overall Result | Conditional Pass |

## 2. Testing Objectives

The initial testing round was conducted to evaluate:

- Event extraction accuracy
- Date and time validation
- Complex schedule processing
- Event selection and editing
- Calendar configuration
- User confirmation
- Structured JSON generation
- Schedule reuse
- Error handling
- User experience

## 3. Test Data Execution Summary

| ID | Test Data | Actual Result | Status |
|---|---|---|---|
| TD-001 | October skating calendar | Selected four CanSkate sessions and generated JSON. | Completed |
| TD-002 | Reused skating calendar | Selected four sessions across two activities and generated JSON. | Completed |
| TD-003 | Doctor's appointment card | Resolved missing time information, updated title, and generated JSON. | Completed |
| TD-004 | Browser screenshot | Correctly reported no calendar events. | Completed |
| TD-005 | Chinese desktop wallpaper | Correctly reported no calendar events. | Completed |
| TD-006 | Halloween event poster | Extracted event information, updated location, and generated JSON. | Completed |
| TD-007 | Youth Drumming Circle poster | Extracted four sessions and suggested a missing year. | Partial |
| TD-008 | Public skating schedule | Processed recurring sessions, cancellations, and individual session selection. | Partial |
| TD-009 | YMCA Youth Programs schedule | Processed a complex schedule and evaluated individual session selection. | Partial |

## 4. Confirmed Event Batches

| Batch | Source | Activities | Target Calendar | Event Count |
|---|---|---|---|---:|
| BATCH-001 | TD-001 | CanSkate | tester | 4 |
| BATCH-002 | TD-002 | CanSkate, Ticket Ice | tester | 4 |
| BATCH-003 | TD-003 | Doctor's appointment | Keshi | 1 |
| BATCH-004 | TD-006 | Halloween Spooktacular | tester | 1 |
| Total | | | | 10 |

Two entries in BATCH-002 were identified as potential
duplicates of entries in BATCH-001.

All four batches generated structured JSON after
explicit user confirmation.

No events were added to an actual calendar application.

## 5. Detailed Functional Test Results

### 5.1 Event Extraction and Validation

| Test ID | Test Scenario | Actual Result | Status |
|---|---|---|---|
| FT-001 | Readable image recognition | Readable schedule images were recognized. | Pass |
| FT-002 | Single appointment extraction | Appointment information was extracted and activity selection was skipped. | Pass |
| FT-003 | Single event poster extraction | Halloween poster was classified as one event. | Pass |
| FT-004 | Multiple event extraction | Four drumming sessions were identified. | Pass |
| FT-005 | Monthly calendar extraction | Skating activities and schedules were extracted. Full source comparison was not completed. | Partial |
| FT-006 | Complex schedule extraction | YMCA activities, time slots, and schedule boundaries were identified. Full extraction accuracy was not independently verified. | Partial |
| FT-007 | Extracted event count | YMCA schedule initially reported 45 weekly time slots, then corrected the count to 49. | Fail |
| FT-008 | Image without events | Both non-event images were correctly rejected. | Pass |
| FT-009 | Handwritten information | Handwritten appointment and schedule information was detected, but some details remained uncertain. | Partial |
| FT-010 | Missing year detection | Missing year was identified in the drumming poster. | Pass |
| FT-011 | Year recommendation | 2026 was suggested based on matching dates and weekdays. | Pass |
| FT-012 | Missing AM/PM | Ambiguous appointment and YMCA activity times were identified. | Pass |
| FT-013 | Missing end time | Missing appointment end time was identified. | Pass |
| FT-014 | End time calculation | 3:00 PM plus 30 minutes resulted in 3:30 PM. | Pass |
| FT-015 | Date and weekday validation | Tested date and weekday combinations were consistent. | Pass |
| FT-016 | Schedule boundaries | Schedule start and end dates were identified. | Pass |
| FT-017 | Session date generation | Thirteen Sunday sessions were proposed within the public skating schedule period. | Pass |
| FT-018 | Cancelled session handling | February 22 was excluded. February 5 did not affect Sunday sessions. | Pass |
| FT-019 | Past-event warning | Warnings were displayed for historical events. | Pass |
| FT-020 | Age requirement extraction | YMCA activity age groups were displayed. | Pass |
| FT-021 | Registration requirement extraction | Activities requiring registration were marked. | Pass |

### 5.2 Event Selection and Editing

| Test ID | Test Scenario | Actual Result | Status |
|---|---|---|---|
| FT-022 | Single activity selection | Wednesday CanSkate was selected. | Pass |
| FT-023 | Multiple activity selection | CanSkate and Ticket Ice were selected together. | Pass |
| FT-024 | Individual session selection | February 1 Public Skate was selected individually. | Pass |
| FT-025 | Multiple individual sessions | Four requested sessions were selected across two activities. | Pass |
| FT-026 | Individual session deselection | Four unwanted skating sessions were excluded. | Pass |
| FT-027 | Invalid selection ID | Invalid ID B8 was rejected. | Pass |
| FT-028 | Selected event count | Selected event count changed from eight to four. | Pass |
| FT-029 | Event title modification | Doctor's name was added to the appointment title. | Pass |
| FT-030 | Event location modification | Modified skating and Halloween locations appeared in final JSON. | Pass |
| FT-031 | Appointment duration | A 30-minute duration was accepted and used to calculate the end time. | Pass |
| FT-032 | Original schedule preservation | A new batch retained the original extracted values instead of inheriting previous edits. | Pass |
| FT-033 | Schedule reuse | Previously extracted schedule was reused without uploading the image again. | Pass |
| FT-034 | Interactive selection | Working checkboxes were demonstrated, but controls were not consistently provided. | Partial |
| FT-035 | Hierarchical session selection | Expandable activity groups and date checkboxes were proposed as a visual mockup. | Not Run |

### 5.3 Calendar Selection and JSON Output

| Test ID | Test Scenario | Actual Result | Status |
|---|---|---|---|
| FT-036 | Configuration loading | Configuration was not loaded during the first batch. It became available later. | Fail |
| FT-037 | Calendar list display | Configured calendar names were displayed in subsequent batches. | Pass |
| FT-038 | Excluded calendar filtering | Excluded calendar was absent from the displayed list. | Pass |
| FT-039 | Single target calendar | Each confirmed batch contained one target calendar. | Pass |
| FT-040 | No automatic calendar selection | User was required to select a calendar. | Pass |
| FT-041 | Final user confirmation | Final JSON was generated only after confirmation in completed batches. | Pass |
| FT-042 | JSON generation | Four confirmed batches generated structured JSON. | Pass |
| FT-043 | Manual JSON validation | Required fields and data formats were reviewed manually. | Pass |
| FT-044 | JSON event count consistency | Confirmed counts matched the number of generated event records. | Pass |
| FT-045 | Potential duplicate detection | Two previously confirmed CanSkate sessions were identified. | Pass |
| FT-046 | Automated schema validation | No automated schema validator was executed. | Not Run |

## 6. Test Result Statistics

| Result | Count |
|---|---:|
| Pass | 38 |
| Fail | 2 |
| Partial | 4 |
| Blocked | 0 |
| Not Run | 2 |
| Total | 46 |

Full pass rate: 82.6%

The full pass rate is calculated using all 46 initial
test cases, including partially verified and unexecuted
cases.

These results are based on retrospective manual review
of the testing conversation.

The results do not represent automated test execution
or independent verification of every extracted record.

Additional test cases FT-047 through FT-060 and
enhancement cases ET-001 through ET-012 are maintained
separately and excluded from these statistics.

Some related behaviours were observed during this round,
but those additional cases were not formally executed.

## 7. Defect Summary

| Defect ID | Related Test ID | Description | Severity | Status |
|---|---|---|---|---|
| BUG-002 | FT-036 | Calendar configuration was not consistently available. | Major | Open |
| BUG-003 | FT-034 | Interactive selection controls were inconsistent. | Minor | Open |
| BUG-004 | FT-007 | Incorrect initial weekly time-slot count for YMCA schedule. | Minor | Open |

BUG-001 was previously reported for the October skating
schedule count. It was subsequently withdrawn because
the reported group totals added up to 51.

However, the original image has not been independently
verified against every extracted event.

See defect-log.md for detailed defect records.

## 8. User Experience Findings

The following usability issues were observed:

- Interactive selection controls were not consistently
  available throughout the workflow.
- Users sometimes needed to type activity IDs.
- Selecting individual dates in complex schedules
  required excessive interaction.
- Missing appointment duration initially required
  additional clarification.
- Event titles did not always include useful available
  appointment information.
- Single-session selection displayed unnecessary
  statistics about unselected sessions.
- Schedule reuse options were not clearly distinguished.

The preferred user experience is a click-based workflow:

1. Upload an image.
2. Select activities and individual dates.
3. Review or edit event information.
4. Select a target calendar.
5. Confirm.
6. Generate structured output.

Text and voice input should remain optional alternatives.

See improvement-backlog.md for proposed enhancements.

## 9. Features Successfully Demonstrated

- Single appointment extraction
- Single event poster extraction
- Multiple event extraction
- Complex weekly schedule processing
- Missing information detection
- Suggested year estimation
- Appointment duration calculation
- Multiple activity selection
- Individual session selection
- Cancellation handling
- Event title and location editing
- Schedule reuse
- Calendar selection
- User confirmation
- Structured JSON generation
- Non-event image detection

## 10. Remaining Test Coverage

Additional testing should cover:

- Unreadable images
- Conflicting dates and weekdays
- All-day events
- Overnight events
- Empty event selection
- Missing calendar selection
- Explicit operation cancellation
- Returning from confirmation to editing
- Changing calendars before confirmation
- Missing or invalid configuration
- Daylight saving time transitions
- Schedule reuse with cancellation information
- Automated JSON schema validation

These cases are retained for later testing.

## 11. Limitations

- Testing was conducted manually in ChatGPT.
- Only eight unique images were used.
- Three schedule scenarios were not completed through
  final JSON generation.
- Full extraction accuracy was not independently
  verified against every original image.
- Interactive controls were not consistently available.
- Hierarchical session selection was demonstrated only
  as a proposed interface.
- Automated schema validation was not performed.
- ICS generation was not tested.
- Apple Calendar and Google Calendar integration
  were not tested.
- No actual calendar entries were created.

## 12. Overall Assessment

| Module | Assessment |
|---|---|
| Image recognition | Satisfactory for tested inputs |
| Event extraction | Functional, requires further accuracy verification |
| Date and time validation | Satisfactory for tested scenarios |
| Event grouping | Functional |
| Complex schedule processing | Functional, count accuracy needs improvement |
| Event selection | Functional |
| Event editing | Functional for tested fields |
| User interface | Needs improvement |
| Calendar configuration | Requires defect fixing |
| Confirmation workflow | Satisfactory |
| JSON generation | Functional, manually validated |
| Schedule reuse | Functional |
| Error handling | Partially verified |
| Calendar integration | Outside current scope |

## 13. Conclusion

The initial V0.1 functional testing round is complete.

The prototype demonstrated the core workflow from
image recognition to confirmed structured JSON output.

Representative inputs included single appointments,
event posters, monthly schedules, complex multi-month
schedules, and images containing no event information.

The initial testing objectives have been sufficiently
addressed to proceed with defect fixing and requirement
refinement.

However, V0.1 is not yet considered stable or
production-ready.

The following actions are recommended:

1. Fix identified defects.
2. Improve interactive activity and session selection.
3. Refine event review and editing.
4. Update approved requirements.
5. Perform targeted regression testing.
6. Implement automated JSON schema validation.
7. Proceed with calendar integration development
   after the core workflow is stable.

Overall result: Conditional Pass.

## 14. Revision History

| Version | Date | Description |
|---|---|---|
| 0.1 | 2026-12-01 | Initial functional testing results |
