# Notice

## Who made what

This repository is an ISMS (Information Security Management System) for **Vardhaka Pay
Technologies Private Limited**, a **fictional** Indian fintech company. It was built by
**Satvik Balla**, starting from an open-source template.

| Part | Origin | Copyright and licence |
|---|---|---|
| Template — structure, documents and checks as they were imported | [kriss-b/llm-iso27001](https://github.com/kriss-b/llm-iso27001), upstream commit `6507e6b`, imported unchanged in the first commit of this repository | Copyright (c) 2026 llm-iso27001 contributors — MIT, see [LICENSE.md](LICENSE.md) |
| Control descriptions in the Statements of Applicability | [ciso-assistant-community](https://github.com/intuitem/ciso-assistant-community), included by the template | Remain under their original licence (AGPL-3.0) — see [CREDITS.md](CREDITS.md) |
| Tools referenced by the checks (prowler, trivy, gitleaks, semgrep and others) | Third-party projects; not included in this repository | Their own licences — see [CREDITS.md](CREDITS.md) |
| Customisations and new work — everything changed or added after the first commit | This project | Modifications Copyright (c) 2026 Satvik Balla — MIT, see [LICENSE.md](LICENSE.md) |

The original template authors, as shown in the upstream git history, include kriss-b,
Christophe Bourguignat and werunthis42069. This project is not affiliated with or endorsed by them.

## How to see exactly what was changed

The first commit contains only the unchanged template. Every later commit is a customisation.
To list everything changed or added since the template:

```bash
git diff --stat $(git rev-list --max-parents=0 HEAD) HEAD
```

Inside documents, the Changelog table at the end of each file shows whether it is template
content, adapted for Vardhaka Pay, or newly created. The labels are explained in
[docs/IMPLEMENTATION_PLAN.md](docs/IMPLEMENTATION_PLAN.md).

## Fictional organisation and sample data

- **Vardhaka Pay does not exist.** Any resemblance to a real company is unintended.
- All evidence in this repository — log entries, incident records, audit results, review
  records — is **illustrative sample data** and is labelled as such.
- **The ISMS is not ISO 27001 certified** (nor ISO 42001 certified), and no certification is claimed. ISO 27001
  certification can only be granted by an accredited certification body after an external audit.
- This project is not affiliated with or endorsed by ISO, IEC, any regulator, or any company
  or product named in the documents.

## Use of an AI agent

The project was built with an AI coding agent (Claude Code), which is also how the
template is designed to be operated. The agent drafted and edited documents; Satvik Balla
made the decisions (organisation, scope, risk appetite, control choices), reviewed each phase
and approved every commit. Commits produced with the agent carry a `Co-Authored-By` line.
