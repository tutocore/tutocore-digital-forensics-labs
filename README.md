# Digital Forensics Practice Labs: Evidence, Hashing and Timeline Analysis

A hands-on introduction to digital forensics and incident response (DFIR) for students. Practice integrity verification, evidence documentation and Windows event log interpretation using synthetic files. No real victim data, live systems, passwords or malware are included.

## Start the lab

Use Python 3.10+ and a terminal opened in this repository. These projects use only the standard library.

```bash
git clone https://github.com/tutocore/tutocore-digital-forensics-labs.git
cd tutocore-digital-forensics-labs
python labs/file_integrity.py data/evidence.txt
python labs/timeline.py data/events.csv
python -m unittest discover -s tests -v
```

| Lab | What you learn |
| --- | --- |
| [Evidence handling](labs/01-evidence-handling.md) | Chain of custody, scope, working copies, reporting |
| [SHA-256 verification](labs/02-integrity.md) | File hashes, matched and changed content |
| [Windows event log timeline](labs/03-event-timeline.md) | Logon, process creation, time normalization and evidence limitations |
| [File metadata inspection](labs/04-metadata.md) | Sizes, timestamps and their limitations |
| [Investigation report exercise](REPORT-TEMPLATE.md) | Findings supported by observations, uncertainty, reproducibility |

## Essential distinctions

An integrity hash describes bytes, not authorship or legal admissibility. A timestamp records an implementation-dependent event and is not always a creation or execution time. An event record is an observation from a particular source, not a complete account of every action.

These examples are for authorized learning on disposable files. Reading a real file may change access metadata. For actual evidence, follow your organization's validated acquisition procedure, use appropriate write protection, preserve originals and document tools and custody. The scripts are educational, not validated forensic acquisition tools.

Continue with [TutoCore's digital and cyber forensics tutorials](https://www.tutocore.in/tutorials/cyber-forensics) for foundational study.

References: [NIST SP 800-86](https://csrc.nist.gov/pubs/sp/800/86/final), [Windows event 4688](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4688).
