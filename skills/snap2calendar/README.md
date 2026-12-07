# Snap2Calendar

**Snap. Select. Generate.**

Snap2Calendar is an AI skill designed to turn photos, screenshots, emails, and activity schedules into calendar-ready ICS files, reducing manual calendar entry.

# Motivation

I often receive my kids' event information through school notices, appointment messages, activity schedules, and posters. Manually entering these events into a calendar can be time-consuming, especially when a schedule contains multiple activities and dates.

## How It Works

1. **Snap** — Take or upload a picture of your schedule, or paste event information.
2. **Select** — Choose the events you want to attend. Review your selections if needed.
3. **Generate** — Generate one ICS file per compatible program series, then open or share each file to your calendar app.


## Getting started

Upload the release ZIP into a new ChatGPT chat. If the skill is recognized, it prompts you to upload a schedule. If not, say “Read SKILL.md in the ZIP and follow it.” ZIP upload alone does not guarantee activation.

## Features

- Automatically extract event details from photos and schedules.
- Automatically select a single event or group multiple events by activity, weekday, and date.
- Select individual dates, entire weekdays, or activity groups.
- Optionally review selected events before generating ICS files.
- Edit event details when needed, exclude cancelled sessions, and flag past dates.
- Generate all program-based ICS files in one confirmation, using RRULE and EXDATE for compatible recurring sessions. Different time slots may require separate files. No calendar configuration.


## Project Status

**Skill V0.6 — Beta candidate**

V0.6 replaces V0.5 single-file batch export with one ICS file per compatible program series. On iPhone 11 using Calendars 5, a combined file imported only its first program; three separate program files successfully imported the seven selected sessions. Weekly RRULE and EXDATE were verified in earlier tests. The updated package still needs end-to-end testing on the device; cross-platform compatibility is not guaranteed. Automatic activation from ZIP upload remains a known limitation.

See [CHANGELOG.md](https://github.com/im-Wen/Snap2Calendar/blob/main/CHANGELOG.md) for version history.

A single valid event is preselected. Multiple dates can be selected individually or using group-level Select all. Review and Generate ICS are available together.
