# Naming

Choose names that help the reader form the right concept quickly. Follow the affected repository's
vocabulary and applicable specific conventions; this baseline sets no casing, prefix, or suffix rules.

## Name the intent and domain concept

- Use domain terminology for domain concepts. Use established technical terms when they accurately
  describe a technical role.
- Use the same vocabulary for the same concept; keep meaningful distinctions when operations differ.
  Do not impose a universal verb table on a project that already distinguishes its operations.
- Distinguish roles or stages rather than appending unexplained numbers. For example, rawEvents and
  normalizedEvents communicate more than data1 and data2. Adapt their spelling to the repository.
- Make names agree with behavior and meaning. A name suggesting a read should not hide an unrelated
  state change; a name suggesting a duration should not actually hold a timestamp.

## Fit the name to its scope

A public or widely used name needs enough context to make sense away from its declaration. A short
local name can be clear when its purpose is immediately visible. Include units or state distinctions
when they prevent a plausible misunderstanding, without repeating context already supplied by a type
or enclosing scope.

Avoid vague names such as data1, data2, stuff, temp, helper, or manager when a clearer concept exists.
These are not banned words: an established role or a very small local scope may already make the
meaning clear. Preserve recognized domain notation and repository idioms rather than mechanically
expanding every abbreviation.

Do not manufacture long names merely to look descriptive. Prefer the shortest name that preserves
the relevant distinction. Rename only within the task's scope and honor existing public contracts;
a vocabulary improvement is not permission for repository-wide renaming.
