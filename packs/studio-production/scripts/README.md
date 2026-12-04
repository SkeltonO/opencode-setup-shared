# Optional QA scripts

Automation must be added only after the environment is inspected. Do not run scripts against the entire home directory or a live project without selecting the target path and understanding the result.

Recommended optional checks:
- Python-based file manifest validator for a chosen delivery folder.
- `ffprobe` metadata validator if installed.
- Hash comparison for source copies.
- Image dimension/profile checks if relevant libraries are installed.

Do not silently rename, delete, convert, or rewrite files. First implementation should be report-only and should print `NOT TESTED` for unavailable checks.
