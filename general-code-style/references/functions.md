# Functions and Structure

Judge functions, methods, procedures, and other callables by readability, responsibility, and
cohesion. Use the repository's established organization and applicable specific conventions.

## Keep the responsibility understandable

A reader should be able to identify the operation, follow its control flow, and understand relevant
inputs, outcomes, and side effects. Avoid mixing unrelated responsibilities. A function coordinating
several steps can still have one coherent responsibility; initialization, work, and cleanup do not
automatically require separate functions.

Prefer straightforward control flow. Reduce nesting or separate detail when that makes the operation
easier to follow, while preserving ordering, state transitions, cleanup, and failure behavior. Choose
names and structure before adding a comment that would only narrate implementation.

## Decompose when it improves understanding

Extract a function when it names a useful concept, separates an unrelated responsibility, or hides
detail that distracts from the caller's intent. Keep cohesive code together when extraction would
force the reader to jump between fragments that make sense only together.

Length and argument count can prompt inspection, but are not universal failure thresholds. Do not
split a function just to reach a fixed line count, put every control-flow block behind a helper, or
bundle parameters solely to satisfy a count. Group inputs when they form a meaningful concept and
make callers easier to understand, respecting existing contracts.

Introduce an abstraction only when it has clear value for the current task. Similar-looking code
may describe different concepts; repeated concepts may warrant sharing. Judge that distinction
before extracting. Do not require a design pattern or polymorphism solely because a branch exists.

## Keep the change local

Preserve the repository's module boundaries, file placement, and test organization. General does not
mandate a directory tree, one class per file, colocated tests, a package entry file, or a service layer.
An unclear function is a reason to inspect its responsibility, not to redesign the surrounding system.

During review, explain the concrete comprehension or maintenance problem and the improvement sought.
Separate an actual repository-rule breach from a discretionary style suggestion. During a style-only
edit, preserve behavior and public contracts; verify affected behavior through the project's relevant
checks if a rename, extraction, or control-flow change could alter it.
