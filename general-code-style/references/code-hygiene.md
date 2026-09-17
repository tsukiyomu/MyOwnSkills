# Code Hygiene

Before finishing a change, inspect the affected code and diff for leftovers from the work.

- Remove print/log statements used only for investigation. Preserve intended CLI output,
  operational logging, and diagnostics that belong to the product's behavior.
- Remove debugger or breakpoint calls left by the investigation.
- Remove obsolete dead implementation and commented-out copies kept "just in case". Confirm that
  apparently unused code is not a supported entry point or used through registration or reflection.
- Remove temporary experiments that are no longer part of the intended implementation.
- Remove resolved or stale TODOs that add no useful context. Keep actionable TODOs with a concrete
  unresolved condition or reason, following the repository's tracking convention. If their status is
  unclear, check before deleting; do not erase an unresolved requirement to make the diff look clean.
- Let version control preserve source history. Keep comments about current constraints and reasons,
  not a running narrative of edits or previous implementations.

Do not confuse disabled obsolete implementation with documentation examples, required notices,
tooling directives, or useful rationale. Update explanations that changed behavior has made stale;
retain those that still help maintainers.

Limit cleanup to the current work unit and affected code. Do not turn residue removal into a broad
rename, dependency change, folder reorganization, or unrelated refactor. If a worthwhile cleanup lies
outside scope, mention it separately rather than silently expanding the task.
