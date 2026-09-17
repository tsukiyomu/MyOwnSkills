# Error Handling

Make failure behavior explicit and intentional using the repository's and language's established
mechanisms. This reference does not select exception syntax, error types, or a failure-return pattern.

## Preserve the meaning of a failure

Do not silently swallow meaningful failures or turn them into apparent success. Preserve useful
context about the operation and its cause when passing a failure onward or translating it for a
caller. Add context where it helps; do not require wrapping at every layer or logging the same failure
at every step. Keep sensitive data out of diagnostic context.

Distinguish failures the current operation can recover from from those it cannot. Handle a failure
where a deliberate recovery or reporting action is possible; otherwise propagate it through the
established contract. Do not catch everything merely to keep execution running or hide a programming
error behind a default value.

If an intentionally best-effort operation may fail without failing its parent, make that choice and
its observation or reporting policy clear. Whether that means a result, logging, a metric, or another
mechanism depends on the project. Do not impose a universal "always log and continue" rule.

## Retry only for a stated reason

Retry only when the failure condition can plausibly change and repeating the operation is appropriate.
Use a clear eligible condition and stopping condition, respecting existing limits, deadlines, and
cancellation. Do not add retries as a generic response to every failure.

Check whether the previous attempt may already have had an effect. A timeout does not prove nothing
happened. For a non-idempotent operation, follow an established deduplication or outcome-checking
mechanism before repeating it; absent such a mechanism, surface the uncertainty rather than blindly
repeating the effect. This principle does not prescribe a distributed-system architecture.

## Account for lifecycle and background work

Keep resource cleanup correct on both success and failure, using the project's normal mechanisms.
When work runs asynchronously or concurrently, make it clear who observes failures and what happens
to remaining work after one operation fails. Do not introduce language-specific constructs or hide
necessary error checks merely to make the success path shorter.
