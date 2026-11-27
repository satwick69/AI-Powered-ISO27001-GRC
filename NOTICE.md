# Notice

## Who made what

This repository is an ISMS (Information Security Management System) for **Vardhaka Pay
Technologies Private Limited**, a **fictional** Indian fintech company. It is a project directed by
**Satvik Balla** and produced with the AI coding agent **Claude Code**, starting from an open-source
template. Section "Roles" below explains exactly who did what.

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

## Roles: Satvik Balla and the AI agent

The project was produced with an AI coding agent (Claude Code), which is also how the template is
designed to be operated. The division of work was:

| Area | Satvik Balla | Claude Code (AI agent) |
|------|--------------|------------------------|
| Goal and ground rules | Set the goal (a customised ISMS to present as a portfolio project) and the rules: keep the template's licence and credits, use a fictional organisation, label sample evidence, never claim certification, check legal requirements against official sources | Followed the rules and enforced them with the validation tool |
| Key decisions (Phase 0) | Chose a fictional Indian fintech; approved the organisation, business model, technology, scope, frameworks and risk appetite proposed by the agent; chose to add the India overlay and the Python tooling | Proposed the organisation (Vardhaka Pay), its context, scope, frameworks and risk appetite |
| Phases 0–3 (setup, attribution, organisation context) | Reviewed and approved each phase before the next started | Did the work, explained it, and stopped for approval after each phase |
| Phases 4–13 (risks, registers, policies, procedures, SoA, evidence, overlays, tooling, documentation) | Asked for these phases to be completed in one run under the approved plan; reviewed the finished project as a whole in a pre-publication review and approved specific corrections. A detailed review of every document by Satvik Balla had not yet taken place when this notice was written | Made the detailed choices within the approved plan — the 21 risks, the 93 control assessments, policy and procedure wording, the sample evidence, the Indian legal mapping — and wrote all documents |
| Code | Requested the validation tool and GitHub Actions | Designed and wrote the Python validation tool, its tests and the workflow |
| Legal research | Required official sources | Researched the requirements and labelled each row with its verification level; this was not independently checked by Satvik Balla or by a lawyer |
| Git history | Owns the repository; commits are made under Satvik Balla's Git identity, using GitHub's private (noreply) email address | Every commit carries a `Co-Authored-By: Claude` line |

In short: Satvik Balla directed the project and made the key decisions; Claude Code did most of the
writing, research and coding. The fictional company's approvals shown in document Changelogs (CEO,
ISMS Owner, and so on) belong to the fictional organisation, not to real people.
