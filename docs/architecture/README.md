# Handbook architecture

The repository is documentation-first and modular. Publish focused, reviewed documents as they become useful; do not create empty chapter files. The [decision record](decisions/0001-modular-handbook.md) explains the initial choices.

## Intended organization

| Location | Intended contents | Status |
| --- | --- | --- |
| `docs/` | Focused modules: foundations, test design, web, mobile, API, gaming, investigation, reliability, automation, and leadership | First foundations guide available; remaining modules planned |
| `case-studies/` | Clearly labeled scenarios, evidence, hypotheses, verification, and regression coverage | Planned |
| `templates/`, `checklists/`, `resources/` | Reusable professional resources | Planned |
| `examples/` | Small, documented code examples and synthetic data | Planned |
| `lab/` | Reproducible exercises with explicit setup and cleanup | Planned; design pending |

These locations are a direction, not a promise that every directory exists today. Chapters XI and XII map to case studies and reusable resources respectively. Link only to content that exists.

## Editorial approach

Each technical module should state its purpose, prerequisites, mechanisms, risks, examples, investigation steps, edge cases, and practical checks where applicable. Cite authoritative sources and specify versions when behavior depends on them. Clearly distinguish established facts, recommendations, observations, and hypothetical causes. Explain trade-offs and limits; avoid repeating material better maintained in another module.

Case studies must distinguish observed evidence from possible causes and confirmed root causes. Remove sensitive details and verify permission before publication. Fictional scenarios must be labeled.

## Quality gates

Documentation CI checks Markdown style and links; reviewers remain responsible for accuracy and appropriate attribution. A future lab should add deterministic tests and cleanup instructions before exercises are accepted. A documentation site is deferred until content and navigation justify it.
