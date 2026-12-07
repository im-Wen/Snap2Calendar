"""Generate one ICS per compatible program series (one VEVENT per file).
CLI: python generate_ics.py output_dir < input.json; or generate(events, output).
All-day end_date is inclusive. Requires Python 3.9+ and IANA zone data.
"""
import argparse
import json
import re
import unicodedata
import sys
import uuid
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo


def escape(value):
    return str(value or '').replace('\\', '\\\\').replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\\n').replace(';', '\\;').replace(',', '\\,')


def fold(line):
    parts = ['']
    for char in line:
        if len((parts[-1] + char).encode('utf-8')) > 75:
            parts.append(' ')
        parts[-1] += char
    return '\r\n'.join(parts)


def local(day, clock, zone):
    naive = datetime.fromisoformat(day + 'T' + clock)
    a = naive.replace(tzinfo=zone, fold=0)
    b = naive.replace(tzinfo=zone, fold=1)
    if a.utcoffset() != b.utcoffset() or a.astimezone(timezone.utc).astimezone(zone).replace(tzinfo=None) != naive:
        raise ValueError('Ambiguous or nonexistent local time: ' + str(naive))
    return a


def normalize(e):
    if not isinstance(e.get('title'), str) or not e['title'].strip():
        raise ValueError('Missing title')
    if e.get('status', 'scheduled') != 'scheduled' or e.get('blocked'):
        raise ValueError('Only confirmed valid scheduled events are accepted')
    if not isinstance(e.get('all_day'), bool):
        raise ValueError('all_day must be boolean')
    if e['all_day']:
        start = date.fromisoformat(e['start_date'])
        end = date.fromisoformat(e['end_date']) + timedelta(days=1)
        tz = ''
    else:
        tz = e['timezone']
        zone = ZoneInfo(tz)
        start = local(e['start_date'], e['start_time'], zone)
        end = local(e['end_date'], e['end_time'], zone)
    if end <= start:
        raise ValueError('End must follow start')
    return (e['title'], e.get('location') or '', e.get('notes') or '', tz, start, end)


def stamp(d):
    return d.strftime('%Y%m%dT%H%M%S') if isinstance(d, datetime) else d.strftime('%Y%m%d')


def utcstamp(d):
    return d.astimezone(timezone.utc).strftime('%Y%m%dT%H%M%SZ')


def offset(d):
    seconds = int(d.total_seconds()); sign = '+' if seconds >= 0 else '-'; seconds = abs(seconds)
    h, rem = divmod(seconds, 3600); m, s = divmod(rem, 60)
    return f'{sign}{h:02}{m:02}' + (f'{s:02}' if s else '')


def vtimezone(tz, first, last):
    zone = ZoneInfo(tz)
    begin = datetime(first.year - 1, 1, 1, tzinfo=timezone.utc)
    finish = datetime(last.year + 2, 1, 1, tzinfo=timezone.utc)
    def state(t):
        d = t.astimezone(zone)
        return d.utcoffset(), d.dst(), d.tzname()
    def component(t, old, new):
        kind = 'DAYLIGHT' if new[1] else 'STANDARD'
        wall = (t + old[0]).replace(tzinfo=None)
        return [f'BEGIN:{kind}', 'DTSTART:' + stamp(wall), 'TZOFFSETFROM:' + offset(old[0]), 'TZOFFSETTO:' + offset(new[0]), 'TZNAME:' + escape(new[2]), f'END:{kind}']
    lines = ['BEGIN:VTIMEZONE', 'TZID:' + tz]
    previous = state(begin)
    lines += component(begin, previous, previous)
    t = begin
    while t < finish:
        nxt = min(t + timedelta(hours=6), finish)
        current = state(nxt)
        if current != previous:
            lo, hi = int(t.timestamp()), int(nxt.timestamp())
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if state(datetime.fromtimestamp(mid, timezone.utc)) == previous:
                    lo = mid
                else:
                    hi = mid
            transition = datetime.fromtimestamp(hi, timezone.utc)
            lines += component(transition, previous, current)
        t, previous = nxt, current
    return lines + ['END:VTIMEZONE']


def generate(events, output):
    if not events:
        raise ValueError('No confirmed events')
    groups = defaultdict(list)
    for e in events:
        title, loc, notes, tz, start, end = normalize(e)
        # Separate different weekdays, preserving the original weekly-series strategy.
        program = e.get("program") or title
        if not isinstance(program, str):
            raise ValueError("Invalid program")
        key = (program, title, loc, notes, tz, start.time() if tz else None, end-start, start.weekday())
        groups[key].append(start)
    files = []
    names = set()
    for (program, title, loc, notes, tz, clock, duration, weekday), starts in groups.items():
        starts.sort()
        if len(set(starts)) != len(starts):
            raise ValueError('Duplicate occurrences in input')
        weekly = len(starts) >= 2 and (starts[-1]-starts[0]).days <= 3640 and all((s-starts[0]).days % 7 == 0 for s in starts)
        if tz and any(s.utcoffset() != (s+duration).utcoffset() for s in starts):
            weekly = False
        batches = [starts] if weekly else [[s] for s in starts]
        for batch in batches:
            first, last = batch[0], batch[-1]
            param = ';TZID=' + tz if tz else ';VALUE=DATE'
            lines = ['BEGIN:VEVENT', 'UID:' + str(uuid.uuid4()) + '@snap2calendar', 'DTSTAMP:' + utcstamp(datetime.now(timezone.utc)), 'SUMMARY:' + escape(title), 'DTSTART' + param + ':' + stamp(first), 'DTEND' + param + ':' + stamp(first+duration)]
            if loc: lines.append('LOCATION:' + escape(loc))
            if notes: lines.append('DESCRIPTION:' + escape(notes))
            if len(batch) > 1:
                count = (last-first).days // 7 + 1
                expanded = [first + timedelta(weeks=i) for i in range(count)]
                excluded = [s for s in expanded if s not in batch]
                if [s for s in expanded if s not in excluded] != batch:
                    raise ValueError('Recurrence mismatch')
                if tz:
                    for s in batch:
                        local(s.date().isoformat(), s.time().isoformat(), ZoneInfo(tz))
                        end = s + duration
                        local(end.date().isoformat(), end.time().isoformat(), ZoneInfo(tz))
                lines.append('RRULE:FREQ=WEEKLY;COUNT=' + str(count))
                if excluded: lines.append('EXDATE' + param + ':' + ','.join(map(stamp, excluded)))
            calendar = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Snap2Calendar//EN', 'CALSCALE:GREGORIAN']
            if tz:
                calendar.extend(vtimezone(tz, first, last + duration))
            calendar.extend(lines + ['END:VEVENT', 'END:VCALENDAR'])
            label = program if program == title else program + '-' + title
            stem = re.sub(r'[^\w-]+', '-', unicodedata.normalize('NFKC', label), flags=re.UNICODE).strip('-_')[:70] or 'event'
            stem += '-' + first.strftime('%Y%m%d') + (first.strftime('-%H%M') if tz else '')
            name = stem + '.ics'
            suffix = 2
            while name.casefold() in names:
                name = f'{stem}-{suffix}.ics'; suffix += 1
            names.add(name.casefold())
            files.append((name, ('\r\n'.join(map(fold, calendar)) + '\r\n').encode('utf-8')))
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    if any((output / name).exists() for name, _ in files):
        raise FileExistsError('Use a fresh output directory')
    written = []
    try:
        for name, data in files:
            path = output / name
            with path.open('xb') as stream:
                written.append(path)
                stream.write(data)
    except OSError:
        for path in written:
            path.unlink(missing_ok=True)
        raise
    return written



if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    try:
        for path in generate(json.load(sys.stdin)['events'], args.output):
            print(path)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(1, f'Error: {exc}\n')
