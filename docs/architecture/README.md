# Handbook architecture

The repository is documentation-first and modular. Publish focused, reviewed documents as they become useful; do not create empty chapter files. The [decision record](decisions/0001-modular-handbook.md) explains the initial choices.

## Intended organization

| Location | Intended contents | Status |
| --- | --- | --- |
| `docs/` | Foundations, design, web, mobile, API, gaming, investigation, reliability, automation, leadership | Foundation, test design, initial web testing collections, and first mobile guides published; others planned |
| `case-studies/` | Labeled scenarios, evidence, hypotheses, verification, and regression coverage | Planned |
| `templates/`, `checklists/`, `resources/` | Reusable professional resources | Planned |
| `examples/` | Documented code and synthetic data | Planned |
| `lab/` | Reproducible exercises with setup and cleanup | Planned; design pending |
| `assets/` | Diagrams and sanitized visual evidence | Planned |

These locations are a direction, not a promise that every directory exists today. Chapters XI and XII map to case studies and reusable resources respectively. Link only to content that exists.

## Editorial approach

Each module should state purpose, prerequisites, mechanisms, risks, examples, investigation steps, edge cases, and practical checks where applicable. Cite authoritative sources and specify versions when behavior depends on them. Distinguish established facts, recommendations, observations, hypotheses, and confirmed findings. Explain trade-offs and limitations.

Use US English, lowercase kebab-case file names except conventional repository filenames, one H1, logical heading levels, relative links, ISO dates, and descriptive image alt text. Use Mermaid where it genuinely improves understanding. See the [reference directory](../references.md) and [glossary](../glossary.md).

Case studies must distinguish observed evidence from possible causes and confirmed root causes. Remove sensitive details and verify permission before publication. Fictional scenarios must be labeled.

## Quality gates

Documentation CI checks Markdown style and local Markdown links. The local-link step runs even if Markdown lint fails, provided checkout succeeded and the job was not cancelled. Workflow actions are pinned to reviewed commit SHAs, and the checkout step does not persist Git credentials. External URLs and anchors are not currently checked by the local script. See the [local validation instructions](../../CONTRIBUTING.md#local-documentation-validation). Reviewers remain responsible for technical accuracy and attribution. A future lab should add deterministic tests and cleanup instructions before exercises are accepted.

Use focused commits and pull requests when appropriate. Contribution forms and the pull request template help standardize review. A documentation site is deferred until content and navigation justify it.
