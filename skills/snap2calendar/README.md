# Snap2Calendar

**Snap. Select. Generate.**

Snap2Calendar is an AI skill designed to turn photos, screenshots, emails, and activity schedules into calendar-ready ICS files, reducing manual calendar entry.

# Motivation

I often receive my kids' event information through school notices, appointment messages, activity schedules, and posters. Manually entering these events into a calendar can be time-consuming, especially when a schedule contains multiple activities and dates.

## How It Works

1. **Snap** — Take or upload a picture of your schedule, or paste event information.
2. **Select** — Choose the events you want to attend. Review your selections if needed.
3. **Generate** — Create an ICS file and open or share it to your calendar app.


## Getting started

Upload the release ZIP into a new ChatGPT chat. If the skill is recognized, it prompts you to upload a schedule. If not, say “Read SKILL.md in the ZIP and follow it.” ZIP upload alone does not guarantee activation.

## Features

- Automatically extract event details from photos and schedules.
- Automatically select a single event or group multiple events by activity, weekday, and date.
- Select individual dates, entire weekdays, or activity groups.
- Optionally review selected events before generating ICS files.
- Edit event details when needed, exclude cancelled sessions, and flag past dates.
- Generate one downloadable ICS file per confirmed batch for regular and recurring events without extra confirmations or calendar configuration.


## Project Status

**Skill V0.5 — Beta candidate (in development)**

V0.5 introduces a simplified selection interface, optional event review, direct ICS generation, and tappable file links. No personal calendar configuration is required.

Weekly recurrence and cancellation handling passed import tests on iPhone 11 using Calendars 5 in V0.3. V0.5 combines unrelated events and recurring series in one ICS file. Importing multiple unrelated events on iPhone still requires verification. V0.5 interactive rendering, native file sharing, and standalone skill installation still require testing. Automatic collapse while scrolling is deferred to a future version.

See [CHANGELOG.md](https://github.com/im-Wen/Snap2Calendar/blob/main/CHANGELOG.md) for version history.

A single valid event is preselected. Multiple dates can be selected individually or using group-level Select all. Review and Generate ICS are available together.
