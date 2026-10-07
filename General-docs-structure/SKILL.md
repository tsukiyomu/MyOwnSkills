---
name: general-docs-structure
description: Plan, organize, and maintain project documentation using architecture, guides, plans, reports, and showcase as common top-level categories. Subdivide by document purpose, business domain, or phase, and maintain indexes and references. Use when creating, filing, or reorganizing docs or other documentation directories; not for restructuring source code.
---

# General Documentation Structure

Create documentation directories that are easy to navigate, have clear responsibilities, and support collaboration across local and cloud development environments. Work within the project and directories specified by the user, without assuming a fixed project path, technology stack, or testing tool.

## Understand the Existing Structure

- Read applicable `AGENTS.md` files, the project README, and documentation indexes to identify directory conventions, generation workflows, and maintenance entry points. A missing entry point does not mean every missing file should be created.
- List the target directory and inspect representative files as needed. Classify them by purpose, primary audience, and maintenance frequency, rather than filenames alone. If ignore rules hide files, use `rg --files --hidden --no-ignore <directory>` only within the target directory.
- Prefer the existing documentation root and naming conventions. Use the guidance below for new structures; adjust existing structures only as needed for the current task, without moving large groups of files merely to standardize directory names. Follow the user's specified structure when provided.
- Distinguish authored documentation, generated documentation, execution artifacts, and editor logs. Update generated documentation through its source files and store execution artifacts according to project conventions.

## Check Existing Conventions and Record New Ones

- Before initial setup or structural changes, check whether documentation conventions already exist. Sources include applicable `AGENTS.md` files, READMEs, contribution guides, documentation build and navigation configuration, and existing directory hierarchies, filenames, and archiving patterns. Inspect only sources relevant to the current scope.
- The absence of `docs/README.md` does not imply the absence of conventions. Distinguish explicitly declared rules from habits observed in a consistent, established structure. Do not turn a single file or incidental layout into a mandatory rule. Investigate discrepancies between declared rules and the actual layout before treating the layout as a new rule.
- During initial documentation setup, newly adopted conventions must be recorded in a maintained project file. Record subsequent additions or changes to conventions as well. Briefly describe the classification dimensions, naming patterns, primary maintenance locations, or archiving rules actually introduced or changed, with their scope and any necessary rationale. Do not copy all of this skill's recommendations into the project.
- Prefer updating the existing primary location for conventions. If no suitable location exists, you may add a short "Documentation Conventions" section to the documentation root's `README.md`, creating that entry file when needed. If `AGENTS.md` or another file already describes a convention adequately, link to it from the index instead of maintaining duplicate rules. Identify the source of observed habits without presenting them as formally adopted rules.

## Top-Level Categories: Start with Document Responsibilities

Most collaborative development projects can start with these five categories. First determine which question a document answers, then choose its location. Create only directories needed by existing content or the current task; do not require all categories at once. Small projects may remain flat.

| Top-level directory | Question answered | Typical content |
|---|---|---|
| `architecture/` | How is the system organized, and how do business and technical workflows operate? | Overall architecture, business workflows, module responsibilities, interface contracts, data models, and key design constraints |
| `guides/` | How does a developer or user perform an operation? | Local startup, cloud environment access, configuration, building, deployment, usage, and troubleshooting |
| `plans/` | What comes next, why, and how will it be accepted? | Implementation plans, priorities, acceptance criteria, task status, and next steps |
| `reports/` | What was done or discovered, and what evidence supports it? | Execution records, results and evidence indexes, investigations, option analysis, and learning explanations when needed |
| `showcase/` | How should the project be introduced to an external audience? | Project introductions, demo instructions, portfolios, interview materials, and presentations of outcomes |

Add these supplementary top-level directories as needed:

- `archive/`: Obsolete specifications, superseded plans, or historical tasks. Suspended, completed, and obsolete are different states; do not automatically archive the first two.
- `reference/`: Lookup material such as API parameters, configuration options, and error codes. Use it when lookup content is substantial or has a separate maintenance source; small amounts can remain in existing topic documents.
- `assets/` or an existing `img/`: Documentation images and resources. Execution artifacts do not belong here merely because they contain images or JSON.
- Other directories: Add them only for a distinct, ongoing documentation responsibility that existing categories cannot reasonably accommodate. Do not create a separate set of top-level categories for every business domain.

`README.md` is the documentation root's reading entry point, linking to major categories and maintenance locations. `CURRENT_PROGRESS.md` or an existing status page summarizes the current phase and gaps. These are entry files, not additional report categories.

## Second-Level Categories: Choose by Purpose and Scale

After selecting the top-level responsibility, choose a subdivision dimension appropriate to that directory. Different top-level directories may use different dimensions, but sibling directories should generally follow one primary dimension. Avoid mixing business domains, statuses, and dates at the same level in ways that make placement ambiguous.

Split into subdirectories when content has several independent topics, readers frequently need to find those topics separately, or the content requires separate maintenance. For a few files, prefer descriptive filenames and an index. Do not impose a fixed file-count threshold or copy a directory merely because it appears in an example.

### reports: Prefer Report Purpose

- `execution/`: What was done, how it was verified, the results, and the limits of the evidence. Record the revision, environment, commands, exit codes, and evidence locations.
- `analysis/`: The problem, its causes, comparisons of options, and reasons for selecting an approach. Recommendations and analytical conclusions do not establish implementation or acceptance.
- `study/`: Use only for onboarding, learning reviews, teaching, or an explicit request for an in-depth explanation. Explain implementation principles and key code, linking to architecture pages and execution records without duplicating the full architecture or execution logs.

For teams already familiar with the project, `architecture/` can explain the system and adopted long-term decisions, `reports/execution/` can preserve execution facts, and `reports/analysis/` can preserve investigations and option comparisons. There is no need to add `study/`. Retain existing learning materials according to their purpose rather than deleting them because they are not currently needed.

When reports become numerous, subdivide `execution/` or `analysis/` by business domain, plan, or phase. For example, in `reports/execution/payments/`, `execution/` is the second-level purpose category and `payments/` is the third-level business category. Keep a small number of reports directly in their purpose directory.

### Other Directories: Select a Primary Subdivision Dimension

| Dimension | When useful | Example paths |
|---|---|---|
| Business domain | Documents are maintained around distinct business areas with stable boundaries | `architecture/orders/`, `plans/payments/`, `plans/membership/` |
| Technical module or subsystem | Readers mainly look up technical documentation by module | `architecture/api/`, `architecture/storage/` |
| Operational task | Readers look up guides by the operation they need to perform | `guides/setup/`, `guides/deployment/`, `guides/troubleshooting/` |
| Environment | Local and cloud procedures differ enough to justify separate maintenance | `guides/local/`, `guides/cloud/` |
| Plan, phase, or version | Work is organized around a migration, release, or implementation phase | `plans/migration/`, `reports/execution/release-v2/` |
| Lifecycle status | Numerous plans need separate active and suspended groupings | `plans/active/`, `plans/suspended/` |
| Original document category | Substantial historical content should retain its original responsibility | `archive/plans/`, `archive/reports/` |

Choose the dimension readers most often use for navigation. Prefer expressing a secondary dimension in filenames, status fields, or indexes; add another level only when separate maintenance warrants it. For example, organize plans by business domain in `plans/payments/` and record suspension in document status fields. If organizing by status in `plans/suspended/payments/`, business domain becomes the next level. Do not maintain the same plan in both locations.

Use consistent business names, such as orders, payments, and membership, across responsibility directories and connect them through index links. Explain shared capabilities in one common location and reference them from business pages. `showcase/` may be subdivided by demo, audience, or delivery context without mirroring the architecture's business tree.

`archive/` may be subdivided by original document category, business domain, phase, or year, choosing the primary dimension that best supports traceability. Preserve original revisions, dates, reasons for archiving, and links to replacements. A few historical files do not require a deep directory tree. Historical execution reports may remain in the execution directory; age alone does not require archiving.

## Content Boundaries and Ongoing Maintenance

### Investigations and Final Decisions

Keep investigations, candidate approaches, comparison evidence, and recommendations in `reports/analysis/`. Record adopted decisions with lasting system implications in the corresponding `architecture/` topic and link to the original analysis.

When there are numerous important decisions, you may use a directory such as `architecture/decisions/` or a business-specific location such as `architecture/payments/decisions/`, following the existing classification scheme. For a few decisions, record them directly in the relevant architecture page. Ordinary changes do not require separate decision files.

Record the context, final choice, rationale, and consequences. Where applicable, identify adoption or supersession status and related implementation. Adoption does not establish implementation or verification; keep these facts distinct and avoid copying the entire investigation.

### Guides and Reference Material

Organize `guides/` around completing an operation and `reference/` around the meaning of a particular parameter, interface, or error code. Guides should link to reference material instead of maintaining duplicate parameter catalogs. Architecture pages explain contracts and design intent; reference material provides itemized specifications.

Commands in startup, deployment, testing, or troubleshooting guides should identify the applicable environment, working directory, prerequisites, and success signals. Clearly mark local and cloud differences. Small differences may be explained within one guide without creating separate directories. Make placeholders and expected output distinguishable from commands to execute.

Reference actual project entry points and check that the steps are complete. Do not describe commands as verified if they have not been executed. Documentation maintenance does not automatically authorize deployment, production operations, or calls to external services.

### Update Documentation When Changes Occur

| Change | Documentation to check first |
|---|---|
| Business workflows, module responsibilities, interfaces, or data models change | Relevant architecture pages and affected interface reference material |
| Configuration, commands, startup conditions, or deployment procedures change | Relevant operational guides and affected configuration reference material |
| A key approach is adopted, revised, or superseded | Relevant architecture decisions and linked analysis |
| Task scope, acceptance criteria, or status changes | Relevant plans and the current progress entry point |
| Execution, acceptance checks, or investigations produce new results | Relevant execution records or analysis reports; propagate verified conclusions to related explanations |

Update only affected documentation, rather than rewriting the whole tree for every change. Structural reorganization requires checking paths and references without rewriting facts or task status. Prefer existing project synchronization rules when present.

## Write and Organize

1. Determine the top-level responsibility, then whether a second-level category is needed and which dimension it should use. Prefer updating existing documents. Split mixed content only when it impairs reading or maintenance, and preserve connections through links.
2. Check relevant source code, configuration, or execution evidence before stating implementation, verification, or completion. Describe proposals, implementation, local passes, cloud passes, and deployment completion separately. Local results do not establish cloud success. Preserve the original date, revision, and environment of historical results.
3. Keep one primary maintenance location for each kind of fact, with summaries and links elsewhere. Stable explanations should not accumulate execution logs, current progress should not duplicate full reports, and learning or showcase materials should not change task status or replace acceptance evidence.
4. Follow the project's existing language and naming conventions for new files. Prefer names that express the topic. Add dates or work-unit identifiers only when needed to distinguish repeated execution records or similar batches.
5. When reorganizing, record old and new paths and check whether destinations already exist. Update entry indexes, relative links inside moved documents, and references to old paths in other documents, site navigation, or scripts. Do not lose historical evidence or overwrite different content merely to tidy directories.
6. For changes limited to structure, preserve the meaning, revisions, dates, and status of the content. Investigate conflicting facts and identify what remains unverified; do not declare new acceptance results as part of reorganization.

## Verify and Deliver

- Check the placement of new and moved files, reachability from indexes, local links, and image references. Access external references only when the task requires verification.
- Use existing documentation build or link-checking entry points where appropriate to the change. Documentation reorganization does not require application tests by default. If tests are needed, follow the project's environment, reporting, and artifact rules.
- Do not create empty directories or placeholder documents without a purpose, manually edit machine-generated results, commit execution artifacts by default, or delete editor logs by default.
- Briefly explain the top-level categories, the dimensions chosen for subdivisions and why, the files changed or moved, verification results, and anything left unverified. State that application tests were not run when the work only involved documentation.
