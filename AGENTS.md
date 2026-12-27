# Mergeval

Read [the brain](brain/BRAIN.md) and [decisions](brain/decisions/README.md).
Use `mise run why -- <path>` and `mise run decision new <slug>` (add `--adr` for architecture).
Cite active records in commits and update brain pages with their mapped code.
Use Linux with OpenSSL, mise and uv. Run `mise run check`, `.repo/test` and
`BASE_REF=origin/master mise run gate` before delivery.

Target master via ready GitHub PR and merge commit. Use babysit-pr and the
[review limits](.repo/reviewers.json). Confirm enrollment before review.
Keep OCR local unless enrolled, two attempts total including failures.
Never trigger reviewers. Fix verified material findings through the last delta.
Never push to master, bypass protections, enable a lane or release implicitly.
Preserve head-specific consent, trusted CI, isolated queues and uncertain write recovery.
