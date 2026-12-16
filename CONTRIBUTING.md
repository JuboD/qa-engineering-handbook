# Contributing

Contributions that improve correctness, clarity, and practical value are welcome. For substantial changes, open an issue to discuss scope before implementation. Small corrections can be proposed directly in a pull request.

## Workflow

1. Describe the problem and proposed change; link any relevant issue.
2. Make a focused change and explain assumptions, limitations, and intended audience.
3. Check Markdown and links using the same tools configured in the documentation workflow. Review rendered Markdown and run relevant tests for any executable example.
4. Open a pull request with a concise summary, validation performed, and any remaining limitations.

## Local documentation validation

From the repository root, use Node.js 22, npm, and Python 3 to run the same checks as CI before committing:

```sh
npx --yes markdownlint-cli2@0.18.1 '**/*.md'
python3 .github/scripts/check_local_links.py
```

Run both commands even when the first fails, correct any reported errors, and rerun both. In particular, keep blank lines around Markdown headings, lists, tables, and fenced code blocks. Do not disable a rule merely to make a failing change pass. The local link checker verifies relative inline link targets, not external URLs or anchors.

After pushing, check the Documentation quality workflow for the exact new commit. A successful push is not a successful CI run. If a check fails, inspect its logs, correct the cause in a focused commit, and verify the new result. If local tooling is unavailable, explicitly report that limitation and use the remote workflow result instead of claiming preflight success.

## Content standards

- Explain the risk, mechanism, investigation, and useful verification where relevant. Distinguish observations from hypotheses and confirmed findings.
- Cite authoritative, current sources for substantive technical claims; link directly to relevant documentation. Verify commands and examples in their stated environment.
- Use fictional or properly anonymized examples and synthetic data. Never submit employer-confidential material, private communications, customer data, credentials, or proprietary code. Anonymization alone may not grant permission to publish.
- Avoid claims about qualifications, experience, results, or metrics that cannot be substantiated.
- Contribute only material you have the right to share under the applicable repository license. Identify third-party material, attribution, and license terms; do not assume it can be relicensed.
- Follow the [code of conduct](CODE_OF_CONDUCT.md). By submitting original content for inclusion, you agree to license it as described in [LICENSE](LICENSE), unless explicitly agreed otherwise.

## Review

Maintainers review technical accuracy, evidence, safety of examples, usability, and license compatibility. CI passing is helpful but does not establish technical correctness.
