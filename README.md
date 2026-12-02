# Evidence Integrity

Create and verify a SHA-256 manifest for files in a local incident evidence folder. The demo uses fictional analyst notes and a fictional email export.

```sh
python evidence.py snapshot examples/evidence > manifest.json
python evidence.py verify examples/evidence --manifest manifest.json
python -B -m unittest discover -v
```

Keep the manifest outside the evidence folder. Verification reports added, changed, and missing paths. It exits with `1` when evidence differs, `2` for an input error, and `0` when everything matches. Preserve the trusted manifest separately. A hash detects differences relative to that snapshot and does not establish who collected or changed a file.

See [Evidence handoff record](docs/evidence-handoff-record.md).
