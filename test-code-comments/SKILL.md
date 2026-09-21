---
name: test-code-comments
description: Add, revise, or review comments and docstrings in tests, fixtures, and test helpers. Explain test intent, controlled dependencies, observation points, fault injection, assertion rationale, and diagnostics without narrating obvious syntax. Not for general production-code commenting or test implementation.
---

# Test Code Comments

Make a test's purpose and proof boundary understandable from the code. Apply this
skill when the user asks to comment, document, or assess comments in test code.
Follow repository and language conventions first. Preserve the user's requested
scope: a request to assess comments does not by itself authorize code edits.

## Decide What Needs Explanation

Read the test and the small set of fixtures or helpers needed to verify each
comment. Prefer clear names, types, and structure for ordinary code. Add a
comment or docstring only when it preserves context a reader cannot reliably
infer from the statements alone:

| Location | Explain when relevant |
| --- | --- |
| Test or module entry | Behavior under test, scenario, and what is real versus controlled. |
| Setup or fixture | Why data, isolation, time, randomness, or dependency choices matter. |
| Fault injection | Exact injection boundary, what is replayed or replaced, and what remains real. |
| Spy or observation | What is recorded, when it is recorded, and whether the original operation still runs. |
| Precondition | Which false positive or misleading failure it prevents. |
| Assertion | The invariant or side effect it proves when the expression alone is ambiguous. |
| Diagnostic artifact | Meaning of stages, counts, reports, and their proof limits. |

A short line can deserve a comment when it establishes a safety boundary,
controls a variable, prevents a false positive, or makes failure attributable.
Length or unfamiliar syntax alone is not a reason to comment.

## Test-Local State

For several ambiguous local observation fields, a compact glossary near the
test or module entry can be clearer than scattered line comments. Describe
their actual recording point, not an assumed outcome. For example:

```text
Test-local state:
- attempts: calls recorded before delegation; failures may be included.
- executions: operations observed after the real executor returns.
- stage: last checkpoint entered, not necessarily completed.
```

Check the implementation before using words such as "sent", "executed",
"completed", or "passed". A wrapper invocation is not proof that an external
provider received a request; a checkpoint label is not proof it succeeded.

## Keep Comments Focused

- Explain test intent and important why, not Python syntax, library API basics,
  or each assignment's obvious what.
- Distinguish test setup from product behavior, and real dependencies from
  mocks, fakes, spies, and replay adapters.
- State only proof supported by the assertions and observation points. Note a
  relevant non-goal when omission would make the test appear broader than it is.
- Keep long workflow tutorials and historical analysis in test documentation,
  not beside every line of code.
- Update or remove stale comments when a test changes; never expose secrets or
  private test data in comments or diagnostic examples.

For production code, continue to prefer self-explanatory structure and types.
Test-local comments can be more explicit because scenario setup and observation
semantics are often invisible to a reader of one function.

## Finish

When editing, keep the change scoped to comments unless the user requests a
behavior change. Check that each new statement matches the code and run only
proportionate validation. A comment-only check does not re-prove a paid or
external integration test; say when such a test was not rerun.
