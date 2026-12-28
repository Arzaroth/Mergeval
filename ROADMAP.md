# Roadmap

The backlog in delivery order, with [terms](brain/glossary.md) and [decisions](brain/decisions/README.md).

## 1 - Single host

- [x] Accept reviewed heads through a local CLI and isolate durable queues.
- [x] Verify candidate CI, merge preconditions and post-merge trees.
- [x] Test restart, cancellation and failure without modifying a repository.

## 2 - Pilot

- [x] Verify Arzaroth/Mergeval with its [dry-run integration](https://github.com/Arzaroth/Mergeval/actions/runs/52166718311).
- [ ] Confirm incident handling and review the first activation separately.

## Later

- [ ] Expand the owner allowlist after an explicit policy decision.

## Not planned

Direct ref writes, automatic rebases and review triggers.
