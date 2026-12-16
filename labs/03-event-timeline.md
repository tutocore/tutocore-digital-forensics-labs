# Lab 3: Windows event log timeline

The supplied CSV is a deliberately simplified fictional export, not an actual EVTX file. The timestamps include different UTC offsets. Normalize each one before sorting.

```bash
python labs/timeline.py data/events.csv
```

| Windows Security event | What it can indicate |
| --- | --- |
| 4624 | A successful logon was recorded |
| 4625 | A failed logon was recorded |
| 4688 | A process creation was recorded if appropriate auditing was enabled |

Expected sequence: failed logon at 09:00 UTC, successful logon at 09:02 UTC, process creation at 09:05 UTC. The sample describes a training account opening a text editor. It does not establish who was physically at the keyboard.

Ask whether the log source is complete, whether system clocks were synchronized and whether the events actually share the same logon session. Absence of 4688 alone does not prove a process never ran: auditing configuration, retention and acquisition gaps can all affect visibility.

Try adding a fictional event with an offset of +05:30 and verify that the output is ordered by UTC time.
