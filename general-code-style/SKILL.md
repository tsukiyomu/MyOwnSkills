---
name: general-code-style
description: >-
  Apply a lightweight, language- and framework-neutral code style and maintainability
  baseline when writing, modifying, or reviewing code. Use as a fallback alongside
  repository rules and available specific code-style skills; do not use it to select
  an architecture or prescribe language-specific conventions.
license: MIT
metadata:
  source: "Adapted from coding-standards 5.1.0 (willey-labs)"
---

# General Code Style

Use this baseline for clear, readable, maintainable code across languages, frameworks,
and project types. Fill gaps left by more specific rules; this skill works on its own
and does not contain a catalog of language, framework, or architecture standards.

## Resolve the applicable rules

Within the user's task and governing instructions, apply code-style sources in this order:

1. **Repository instructions and conventions:** applicable AGENTS.md, CONTRIBUTING.md,
   repository documentation, and established conventions in the affected area.
2. **Repository tooling:** formatter, linter, static analyzer, and project configuration.
3. **Applicable specific code-style skills:** language, framework/ecosystem, or project type.
4. **This general baseline:** only where the sources above leave room for judgment.

Read the relevant repository guidance, tool configuration, and nearby code before choosing
style. For mechanical formatting, the configured formatter/linter is the source of truth.
Do not replace its output or reconfigure it to satisfy this skill's preferences. If repository
instructions and tooling themselves conflict, identify that conflict and follow the governing
instructions; the general baseline is not a reason to override either.

## Compose with specific skills

Use a matching specific skill only when the current agent's skill catalog actually exposes
it and its scope applies to the code being changed or reviewed. Combine its relevant guidance
with this baseline and repository rules; it overrides General within its scope, while
repository instructions and tooling retain precedence. In mixed projects, judge applicability
per affected area rather than imposing one area's conventions on the whole repository.

If none is available, continue with **repository rules + general-code-style**. Do not invent
skill paths, require one skill to invoke another, or block work because a specific skill is
missing. General does not supply missing language syntax or framework architecture policies.

## Stable baseline

1. Follow repository rules first.
2. Let formatter/linter own mechanical formatting.
3. Prefer self-explanatory names, types, functions, and code structure.
4. Use clear, domain-meaningful names and consistent vocabulary.
5. Keep functions focused and control flow readable; judge cohesion, not a fixed line count.
6. Use **Necessary What + Important Why** for comments when they add useful information.
7. Handle errors explicitly and intentionally, preserving useful context.
8. Remove investigation-only debug residue and obsolete dead or commented-out code in scope.
9. Avoid unrelated cleanup or refactoring; preserve behavior and contracts during style edits.
10. Let more-specific applicable rules override this fallback baseline.

## Read details as needed

Load only the references relevant to the current decision; do not load every file by default.
Examples illustrate intent, not mandatory naming syntax or formatting.

| Decision | Reference |
| --- | --- |
| Whether a comment helps, what it should say, or how much explanation is needed | [comments](references/comments.md) |
| Identifier meaning, vocabulary, and scope | [naming](references/naming.md) |
| Responsibility, control flow, and useful decomposition | [functions](references/functions.md) |
| Failure visibility, context, recovery, and retries | [error handling](references/error-handling.md) |
| Formatting ownership and consistency | [formatting](references/formatting.md) |
| Debug residue, stale comments, dead code, and cleanup scope | [code hygiene](references/code-hygiene.md) |

## Evolve from practice

For a new language, framework, or project type, start with repository rules and applicable
official conventions. When the same guidance recurs, consider recording it in notes or a
reference outside General. Create an independent specific skill only once the rules are stable,
reused, and have a distinct application. Do not prebuild empty specific skills or expand this
baseline into Python, Go, Java, TypeScript, Spring Boot, cloud API, or distributed-system guides.
