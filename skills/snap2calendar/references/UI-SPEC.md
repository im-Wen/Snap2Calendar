# V0.4 canonical interface

Welcome: use the exact three-line Snap. Select. Generate. onboarding in SKILL.md when there is no source. Otherwise immediately extract.

- One clear event: preselected, title/date/time/location, Generate ICS only.
- Multiple events: program → weekday/time slot → actual dates. Initially unselected except explicit choices. Program and weekday checkboxes select all valid dates in their group; individual date chips toggle selection. Manual collapse never changes selection.
- No cancelled/no-activity dates, calendar grid, event counts, calendar choice, routine edit controls, recurrence preview or required extra review. Display past-date warnings and unresolved or suggested details. Block invalid sessions. Allow intentional past-date selection and edits on request.
- At the bottom: Show Selected Events (highlighted first) and Generate ICS (also available). The optional review appears directly below the first button, listing only selected dates, names, times and location. Do not rely on host scrolling. Keep original list above. Highlight Generate ICS after review.
- Generate ICS works directly and is final confirmation. Display named tappable ICS cards immediately below; request automatic download for a single file when supported. No separate mandatory download button. For separate files, import each. Do not claim native import or sharing succeeded.
- Selection changes invalidate old displayed file links. Auto-collapse on scroll is deferred.

## Template

Populate the `s2c-data` JSON script node in `assets/selection-interface.html`; replace literal `<` with `\u003c` in serialized JSON to avoid markup injection. Follow `event-schema.json`. Use actual occurrences only, verified UTC stamps from IANA zone conversion for timed events and exclusive end for all-day. If source details need correction, set blocked true with a warning. The host can implement the same layout in its native renderer. Local file cards are Blob URLs, not native attachments. Host-backed Python output is preferred; use text selection if interactive support or download fails.

## Acceptance tests (pending device verification)

Test welcome without input; single event preselection; multiple alternatives; program/weekday/date selection; partial checkbox states; manual collapse; optional review; button priority; direct generation; past warning; blocked invalid dates; file cards; exact selected occurrences; recurrence with exclusions; no personal calendar; no extra confirmation; iPhone file open/share/import; fresh chat with no configuration.
