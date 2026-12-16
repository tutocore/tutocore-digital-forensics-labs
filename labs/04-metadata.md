# Lab 4: Inspect file metadata

Work only on the bundled sample or a disposable copy.

```bash
python -c "from pathlib import Path; from datetime import datetime, timezone; s=Path('data/evidence.txt').stat(); print('bytes:', s.st_size); print('modified UTC:', datetime.fromtimestamp(s.st_mtime, timezone.utc).isoformat())"
```

The size describes the length of the file in bytes. The modification timestamp is filesystem metadata, not automatically evidence of user activity. Copying utilities may preserve timestamps or assign new ones. Unix ctime generally represents a metadata change, not creation time.

Copy the sample normally, compare sizes and modification times, and explain the differences you observe. Do not infer execution from a file timestamp alone.
