# Formatting

**Consistency matters more than personal formatting preference.**

Use repository instructions and configured tooling. Let the formatter/linter own mechanical choices
such as indentation, quote style, import ordering, line wrapping, and brace placement. Run the
repository's relevant formatting checks when appropriate; do not manually undo tool output or change
configuration to match this baseline.

General defines no tabs-versus-spaces choice, column limit, single-versus-double quote preference,
import-sorting strategy, brace placement, or language-specific layout. It also imposes no universal
function declaration order or default line length.

Where tooling leaves a choice open, follow documented conventions and nearby code in the affected
area. Where neither exists, consult applicable official conventions rather than inventing a universal
General setting. If repository instructions and configured tools disagree, identify the conflict and
follow the governing instructions; do not resolve it with personal preference.

Keep formatting changes within the task's scope. Avoid unrelated whole-file or repository-wide
formatting churn; follow the project's normal workflow when its tools necessarily reformat touched
files. A formatting-only edit should leave program behavior unchanged.
