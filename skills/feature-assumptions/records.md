# Shared decisions

Use one file per business flow in the primary checkout at `context/decisions/<feature>.md`. Find the primary checkout from the first worktree in `git worktree list --porcelain`. Search that directory directly, including ignored Markdown, for related concepts and affected roles across features. Read relevant records in full. Reuse an existing lowercase hyphenated slug across PRs. Reference other flows by file and ID instead of duplicating their rules.

Run the bundled helper from anywhere in the project with Python 3.9+ on Unix. Resolve the script relative to this document.

```sh
python3 /path/to/scripts/decisions.py waitlist
python3 /path/to/scripts/decisions.py waitlist --append REVISION <<'EOF_ENTRY'
## waitlist-001 | 2026-12-26 | PR 1, story S2
- Choice: Count confirmed companions toward capacity.
- Reason: Each companion occupies a seat.
- Reopen when: The host can set a separate companion quota.
- Source: User approved PR 1, decision 2.
- Supersedes: none
EOF_ENTRY
```

Use the revision printed by the read. On conflict reread, reconcile and skip duplicates before retrying. Use the real approval date, a stable unique ID and explicit scope. Mark missing rationale as unknown and default to reopening on explicit user revision. Append replacements naming superseded IDs, preserving history. A reopening condition triggers review, never automatic reversal. Flag contradictory active entries and pause only affected work until resolved. A clear user override settles the issue without asking twice.

Only the thread receiving approval writes settled choices. Keep proposals, private audit logs, secrets and personal data out. Approval proves intent only. Respect read-only requests and repository tracking rules. Never force-add ignored records. Without the helper use the same path with a single designated writer and reread before appending. For bare repos use the original checkout supplied in the handoff. If inaccessible, pass sanitized active entries with IDs and revision to workers, route updates back to the owner and disclose missing synchronization. Never silently create a second history. Refresh before each PR, handoff, review and completion. Notify affected active threads of changes or flag outstanding handoffs if unreachable.

## Active choices and path review

Run `python3 /path/to/scripts/decisions.py waitlist --active` for current entries and the SHA-256 revision of the **entire file**. Use that revision for append. The plain read still returns full history. Start each entry with the heading above, use single-line fields and list earlier same-file IDs separated by commas in `Supersedes`, or `none`. Replacing a replacement never revives older decisions. On parsing errors inspect the full record before relying on a filtered result.

Optionally include `- Paths: src/waitlist/**/*.ts, tests/capacity.py`. Patterns are case-sensitive and relative to the repository root. Use slash separators, shell wildcards within a segment and a whole segment `**` for zero or more directories. Commas separate patterns.

Run `python3 /path/to/scripts/decisions.py --matching src/waitlist/add.ts tests/capacity.py` to list active candidates across flows. A match prompts review of the reopening condition. It cannot establish that the condition holds. Keep searching by concept for untagged records and indirect effects.

## Product and feature philosophy

Alongside concrete decisions read approved guidance in the primary checkout under `context/philosophy/product.md` and `context/philosophy/feature-<flow>.md` for each affected business flow. Search related flows by concept. Missing files mean unknown guidance. Use the same helper with `--philosophy` for every read and append, for example:

```sh
python3 /path/to/scripts/decisions.py --philosophy product --active
python3 /path/to/scripts/decisions.py --philosophy feature-waitlist --active
```

Apply the same privacy, single-owner, revision, refresh, replacement and handoff rules as decisions. Include both scopes' IDs and revisions in handoffs. Use the full history for retrospectives. Only append explicitly approved guidance with `--philosophy SCOPE --append REVISION`. Example format:

```md
## waitlist-p1 | 2026-12-26 | feature-waitlist
- Kind: trade-off
- Choice: Prefer keeping groups together when allocating seats.
- Reason: Splitting a family can make attendance impractical.
- Limits: Applies to requests submitted together.
- Evidence: waitlist-001, PR 1, story S2
- Source: User approved retrospective item 2 for PR 1
- Reopen when: Guests can accept partial allocation.
- Supersedes: none
```

Distinguish a principle (general aim), preference (usual default), trade-off (which goal wins under a constraint) and exception (bounded departure referencing a broader rule). Cite any related product ID in Evidence. Supersede only within a file. Never store inferred guidance as confirmed.

Use guidance to critique a concrete flow. Explain the user impact, give a relevant precedent and recommend a choice. Distinguish genuine conflicts from scoped exceptions. Current explicit instructions govern the task. A different choice does not silently rewrite philosophy. Resolve only material ambiguity with the user and carry tensions into the retrospective. Keep inferred lessons in the working handoff until approved.
