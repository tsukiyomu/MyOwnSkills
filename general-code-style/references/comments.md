# Comments

Use **Necessary What + Important Why**. Prefer expressing obvious What through names, types,
functions, and structure. A high-level What comment remains useful when purpose or responsibility
is not readily apparent from the code. Apply repository documentation requirements first.

## Decide whether a comment adds information

Before adding a comment, ask whether a clearer name, type, function, or small structural change
within the task would express the same information. Prefer that improvement when it helps readers;
do not expand a style edit into a public API change or unrelated refactor just to avoid a comment.

| Situation | Useful default |
| --- | --- |
| Simple code with clear intent | Usually no comment |
| Public interface or important abstraction | Explain What, contract, or usage when the signature and surrounding documentation leave a gap |
| Complex implementation | Add Necessary What and Important Why where they help the reader |
| Obvious implementation step | Do not translate its syntax into prose |

Complexity alone does not require a comment. Do not require a comment or docstring on every
function, forbid all What comments, or require all comments to contain both What and Why.

## Necessary What: explain the level the reader cannot see

Describe purpose, responsibility, lifecycle step, state transition, orchestration intent, or a
high-level transformation. Avoid narrating each operation.

These illustrative snippets use pseudocode; adapt comment syntax to the repository:

```text
# Redundant: the code already says this.
# Sort users by creation time.
sort(users, by = creationTime)
```

When a series of transformations hides the larger purpose, this can add useful orientation:

```text
# Collapse raw execution events into one user-visible session timeline.
```

High-level What can also help with algorithms, state machines, lifecycle code, concurrent or
asynchronous flows, long transformations, cross-module orchestration, and complex test boundary,
fake, or spy setup. Keep it only when it adds meaning beyond the local names and structure.

## Important Why: preserve context the code cannot express

Explain a non-obvious constraint, invariant, trade-off, compatibility reason, lifecycle requirement,
or design decision. State the concrete reason, and cite a durable issue or specification when useful.

```text
# Rebuild canonical session state from persisted events before applying the new result.
# A retry or worker handoff may have made the in-memory state stale.
```

Use enough lines to explain the relevant context clearly; there is no one-line limit. Keep the
explanation proportionate to the reader's need. Replace vague labels such as "Handle error",
"Process data", or "Fix state" with the actual intent or constraint, or remove them if redundant.

## Keep comments accurate

For public interfaces, document non-obvious inputs, outcomes, side effects, failure conditions,
or usage constraints as needed; do not merely restate the signature. Follow repository doc formats.
When behavior changes, update or remove the affected explanation. Preserve comments that carry
required notices, tooling meaning, contracts, or durable rationale. Keep edit history and chat
narration out of source; see [code hygiene](code-hygiene.md) for cleanup boundaries.
