# Lab 2: Compute and compare SHA-256 file hashes

```bash
python labs/file_integrity.py data/evidence.txt
```

Copy the file to a temporary folder. Hash the copy using the same command with its path. Then modify only the copy and hash it again. Record all three digests. The unchanged copy should match the first digest; after a byte change it should differ. Newline conversion itself can change hashes.

To compare against a known digest, pass the hexadecimal value as --expected. Exit code 0 means a match (or successful calculation without an expected value), 1 means mismatch or input error.

On Windows, PowerShell's Get-FileHash with -Algorithm SHA256 provides an independent implementation. On Linux, sha256sum is commonly available.

**Questions:** Why read large files in blocks? Why record the algorithm with the digest? What would you investigate if two supposed copies did not match?
