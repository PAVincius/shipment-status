# Hook samples

Pipe one into your hook from the repository's root folder. Results are for a hook that protects migrations on `main`.
Paths here are relative; Claude Code usually sends absolute paths, so a hook should handle both.

| Sample | Expected exit code |
| --- | --- |
| `edit_existing_migration.json` | 2 |
| `write_existing_migration.json` | 2 |
| `write_new_migration.json` | 0 |
| `edit_code.json` | 0 |
