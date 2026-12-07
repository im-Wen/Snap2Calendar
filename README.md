# Snap2Calendar

**Snap. Select. Generate.**

Snap2Calendar is an AI skill designed to turn photos, screenshots, emails, and activity schedules into calendar-ready ICS files, reducing manual calendar entry.

![Version](https://img.shields.io/badge/Version-v0.6-blue)
![Status](https://img.shields.io/badge/Status-Beta-orange)
[![Download Skill](https://img.shields.io/badge/Download-Skill_ZIP-brightgreen)](https://github.com/im-Wen/Snap2Calendar/releases/download/v0.5/snap2calendar-v0.5-beta.zip)

## Download

**Current version: V0.6 - Program-Based Export**

[📦 Download Snap2Calendar V0.6](https://github.com/im-Wen/Snap2Calendar/releases/download/v0.6/snap2calendar-v0.6-beta.zip)

[Release Notes](https://github.com/im-Wen/Snap2Calendar/releases/tag/v0.6)

## How It Works

1. **Snap** — Take or upload a picture of your schedule, or paste event information.
2. **Select** — Choose the events you want to attend. Review your selections if needed.
3. **Generate** — Create an ICS file and open or share it to your calendar app.

## Features

- Automatically extract event details from photos and schedules.
- Automatically select a single event or group multiple events by activity, weekday, and date.
- Select individual dates, entire weekdays, or activity groups using Select All.
- Display a live count of selected events.
- Optionally review selected events before generating an ICS file.
- Edit event details when needed, exclude cancelled sessions, and flag past dates.
- Generate a single downloadable ICS file containing all selected events, including recurring events, without extra confirmations or calendar configuration.

# Motivation

I often receive my kids' event information through school notices, appointment messages, activity schedules, and posters. Manually entering these events into a calendar can be time-consuming, especially when a schedule contains multiple activities and dates.

## Project Status

**Skill V0.6 — Beta candidate**

V0.5 single-file export failed the multi-program import test on iPhone 11 using Calendars 5. Three separate program files successfully imported all seven selected sessions in the follow-up test. V0.6 implements that strategy in both generators. Earlier tests verified RRULE and EXDATE handling. The updated package still needs end-to-end device regression; compatibility with other calendar apps is not guaranteed. ZIP-only automatic activation remains a known limitation.

See [CHANGELOG.md](https://github.com/im-Wen/Snap2Calendar/blob/main/CHANGELOG.md) for version history.
