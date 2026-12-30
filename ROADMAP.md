# Roadmap

Mergeval's goal is to let people and agents work in parallel while one queue
controls what lands on each protected branch. GitHub pull requests remain the
primary way to submit changes. An authorized operator selects a reviewed head,
and Mergeval verifies it against the current target before merging.

See the [safety model](brain/architecture.md), [terms](brain/glossary.md) and
[decisions](brain/decisions/README.md).

## Shipped on a single host

- [x] Accept reviewed heads through a local CLI and isolate durable queues.
- [x] Verify candidate CI, merge preconditions and post-merge trees.
- [x] Test restart, cancellation and failure without modifying a repository.
- [x] Verify Arzaroth/Mergeval with its [dry-run integration](https://github.com/Arzaroth/Mergeval/actions/runs/52166718311).
- [x] Start the [live pilot](OPERATIONS.md#arzarothmergeval-pilot) on `Arzaroth/Mergeval@master`.

## P0 - Establish pilot reliability

- [ ] Review the first activation and rehearse [incident recovery](OPERATIONS.md#recovery).
  Confirm that an uncertain merge holds its queue until the outcome is known.
- [ ] Measure queue wait separately from integration time. Track failures by
  cause, confirmed defects caught before merge, runner minutes and API requests
  per landed PR. Count retries and speculative runs in the cost.

## P1 - Enforce and test the rules

- [ ] Move repeatable checks from agent instructions into repository tooling
  and queue admission. For example, compare declared review attempts with
  trusted review history where available. Keep operators responsible for
  judging findings and authorizing the reviewed head.
- [ ] Replay concurrent enqueue, cancellation and restart sequences with
  deterministic schedules. Inject lost responses and crashes around each write.
- [ ] Use mutation tests to check that the suite detects weakened review and CI
  checks, including a successful run for the wrong candidate.
- [ ] Investigate whether we can formally prove that a changed head invalidates
  consent and that recovery after an ambiguous merge never repeats the write.

## P2 - Experiment with higher throughput

- [ ] Separate the identity of a candidate from its GitHub PR number. Preserve
  the link to the PR, authorized head, target, tested tree and review evidence.
- [ ] If pilot data shows a queue bottleneck, compare small batches against
  the current [one-PR lookahead](brain/architecture.md#coordination-under-load).
  Test sensitive changes alone. Split failing batches to isolate failures and
  revalidate each remaining candidate against its actual target.
- [ ] Compare wait time, verification cost and defects caught with the pilot
  baseline. Keep speculative results advisory.

## Research - Publication without a PR

Investigate whether a queue could construct and test the exact commit to
publish, then advance the target only if its tip still matches the tested
base. Evaluate how to preserve explicit consent, independent review, branch
protections, audit history and recovery after an uncertain write.

Direct ref writes remain outside the [approved merge path](brain/decisions/DEC-20261227-dee69c-queue-first-merge.md).
Changing that path requires a separate architecture decision and authorization.

## Rollout

- [ ] Expand the owner allowlist after an explicit policy decision.

## Not planned

Automatic rebases and review triggers.
