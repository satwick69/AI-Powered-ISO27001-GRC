# PROJECT_PLAN.md — Recreating `llm-iso27001` on Windows

> **Goal:** make an exact copy of the open-source project
> [kriss-b/llm-iso27001](https://github.com/kriss-b/llm-iso27001) in my own GitHub account,
> understand how it works, and learn the ISO 27001 ideas behind it.
>
> **Rules for this project (also for Claude Code):**
> - Reproduce the project as it is. **No new features, no redesign, no renaming.**
> - Keep `LICENSE.md` and `CREDITS.md` exactly as they are (attribution and licence).
> - Explain things in simple English. Ask before pushing to GitHub.

---

## 1. What this project does

Imagine a company wants to prove to its customers that it keeps their data safe.
A well-known way to prove this is to get **ISO 27001 certified**. ISO 27001 is an
international rulebook for information security.

To pass ISO 27001, a company needs an **ISMS** — an *Information Security Management System*.
That sounds like software, but it is really **a set of documents and habits**:

- **Rules** (policies) — e.g. "everyone must use multi-factor login".
- **Instructions** (procedures) — e.g. "how to make and test a backup".
- **Lists** (registers) — e.g. "all our laptops, servers and suppliers".
- **Diaries** (logs) — e.g. "on 3 March we tested restoring a backup and it worked".
- **Checks** — small tests that prove the rules are really being followed.

This project is a **ready-made ISMS template**, written for a pretend company called
**ACME CORP**. Everything is plain text (Markdown `.md` files) stored in Git.

The clever idea: it is designed to be read and maintained by an **AI coding agent**
(like Claude Code). You open the folder in Claude Code and say things like
*"Replace ACME CORP with our company name"* or *"Run all the checks and tell me which pass"*.
The AI reads the files, follows the rules in `AGENTS.md`, and edits the documents for you.
A human security expert still reviews everything.

**Important facts:**

| Question | Answer |
|---|---|
| Is there any program code (Python, JavaScript…)? | **No.** 121 files: 119 Markdown files + 1 small JSON file (`plugin.json`) + `.gitignore`. |
| Does it need to be built or compiled? | **No.** |
| Does it need a local AI model / GPU? | **No.** Your laptop (8 GB RAM, GTX 1650) is more than enough. |
| What "runs" it? | An AI agent such as Claude Code, which reads the files. |
| Licence | **MIT** — free to copy and change, but you must keep the copyright notice. |

### Key ISO 27001 words (simple version)

| Word | Simple meaning |
|---|---|
| **ISO 27001:2022** | The international standard (rulebook) for managing information security. 2022 is the latest version. |
| **ISMS** | The whole "system" of rules, lists, records and reviews a company uses to stay secure. |
| **Clauses 4–10** | The *must-do* management part: understand your company (4), leadership (5), planning & risks (6), support & documents (7), doing the work (8), checking & audits (9), improving (10). |
| **Annex A** | A menu of **93 security controls** (good practices) in 4 groups: Organisational (A.5), People (A.6), Physical (A.7), Technological (A.8). |
| **Control** | One specific security practice, e.g. A.8.13 "Information backup". |
| **SoA (Statement of Applicability)** | A big table: for each of the 93 controls, *do we use it? why? is it done? which document covers it?* |
| **Risk** | Something bad that could happen (e.g. "hacker steals customer data"). |
| **Risk register** | The list of risks, how likely and how harmful they are, and what we do about them. |
| **Risk treatment** | What we decide to do with a risk: **Mitigate** (reduce it), **Accept**, **Transfer** (e.g. insurance), or **Avoid**. |
| **Evidence** | Proof that the system really runs over time — logs, records, completed reviews. Auditors want this. |
| **Internal audit / Management review** | The company checking itself, and bosses reviewing how security is going (Clause 9). |
| **Nonconformity / Corrective action** | Something not done right, and the fix for it (Clause 10). |
| **Overlay** | An extra standard added on top of ISO 27001 without copying it (ISO 42001 for AI, NIS 2, etc.). |

---

## 2. Complete folder structure

```
llm-iso27001/
├── README.md                         ← Project introduction and how to use it
├── AGENTS.md                         ← Rules the AI agent must follow
├── CONTRIBUTING.md                   ← How others can contribute
├── CREDITS.md                        ← Other open-source projects used (attribution)
├── LICENSE.md                        ← MIT licence (must be kept!)
├── plugin.json                       ← Small "label" describing the project as an agent plugin
├── .gitignore                        ← Tells Git to ignore .DS_Store (a Mac junk file)
├── statement_of_applicability.md     ← MASTER INDEX: all clauses + 93 Annex A controls
│
├── policies/        (26 files)       ← THE RULES
├── procedures/      (9 files)        ← THE HOW-TO STEPS and blank templates
├── risks/           (2 files)        ← Risk method + risk register
├── incidents/       (3 files)        ← Incident log, response plan, report template
├── checks/          (40 files)       ← Compliance checks, one per control
│
├── run/                              ← LIVING EVIDENCE (changes as the ISMS operates)
│   ├── registers/   (6 files)        ← Current lists: assets, suppliers, actions...
│   ├── logs/        (5 files)        ← Diaries: training, access reviews, backups...
│   └── records/examples/ (1 file)    ← A filled-in example incident report
│
├── skills/operate-isms/SKILL.md      ← Instructions packaged as an AI agent "skill"
│
├── iso42001/                         ← OVERLAY: ISO 42001 (managing AI systems)
│   ├── statement_of_applicability_iso42001.md
│   ├── policies/    (3 files)
│   ├── procedures/  (2 files)
│   └── checks/      (7 files)
├── en18286/                          ← OVERLAY: EN 18286 (EU AI Act quality system)
│   ├── statement_of_applicability_en18286.md
│   └── policies/regulatory_compliance_strategy_policy.md
├── nis2/recyf/                       ← OVERLAY: NIS 2 (EU law), French version "ReCyF"
│   ├── statement_of_applicability_recyf.md
│   └── checks/      (3 files)
└── aiuc-1/                           ← OVERLAY: AIUC-1 (AI agent certification)
    └── statement_of_applicability_aiuc-1.md
```

Total: **121 files**, about 0.64 MB (the full Git history adds more on top of that).

---

## 3. What each important file does

### Root files

| File | Purpose |
|---|---|
| `README.md` | Explains the project, the design principles, example prompts for the AI, and tips. **Read this first.** |
| `AGENTS.md` | The "house rules" for the AI: read everything first, use relative links, no duplicate content, commit every change, follow the file-naming system. |
| `statement_of_applicability.md` | The heart of the project. A table of every ISO clause and all 93 Annex A controls, with status (✅ ⚠️ ❌ ❓) and a link to the document that covers it. Everything starts as ❓ TBC (not checked yet). |
| `LICENSE.md` | MIT licence. You may copy it, but **must keep this file**. |
| `CREDITS.md` | Lists tools and projects used (prowler, trivy, gitleaks, semgrep, CISO Assistant…). Some SoA descriptions come from CISO Assistant (AGPL-3.0 licence) — another reason to keep this file. |
| `CONTRIBUTING.md` | How to suggest improvements (issues and pull requests). |
| `plugin.json` | Name, version, description and keywords so agent tools can recognise it as a plugin. |
| `skills/operate-isms/SKILL.md` | A short instruction sheet that teaches an AI agent how to operate this ISMS. |

### The file-naming system (from `AGENTS.md`)

The end of each file name tells you what kind of document it is:

| Ending | Meaning | Example |
|---|---|---|
| `_policy` | Rules | `access_control_policy.md` |
| `_procedure` | Step-by-step instructions | `backup_procedure.md` |
| `_plan` | Playbook for one situation | `disaster_recovery_plan.md` |
| `_template` | Blank form to fill in | `incident_report_template.md` |
| *record* | A filled-in template (in `run/records/`) | `inc_example_001_incident_report.md` |
| `_register` | Current list of things | `assets_register.md` |
| `_log` | Diary of past events (only add, never delete) | `training_log.md` |
| `_check` | A test that a control is working | `a08_24_tls_expiry_check.md` |

They link together like a chain:
**policy → procedure/plan → template → record → register/log → check**

Every policy, procedure and template ends with a **Changelog** table (version, date, owner, approver, changes).

### `policies/` — the rules (26 files)

| File | Simple meaning |
|---|---|
| `isms_policy.md` | The main ISMS document: company context, scope, interested parties, objectives (Clauses 4–6). |
| `information_security_policy.md` | The top-level security promise from management. |
| `roles_and_responsibilities_policy.md` | Who is responsible for what. |
| `risk_assessment_policy.md` | Rules for how risks are judged. |
| `access_control_policy.md` | Who can access what; passwords; MFA. |
| `acceptable_use_policy.md` | How staff may use company computers and accounts. |
| `asset_management_policy.md` | Keeping track of devices, systems and data. |
| `data_classification_policy.md` | Labelling data as public / internal / confidential. |
| `data_protection_policy.md` | Protecting personal data (privacy, GDPR). |
| `data_retention_disposal_policy.md` | How long to keep data and how to delete it. |
| `disposal_destruction_policy.md` | Safely destroying old devices and paper. |
| `cryptography_policy.md` | Rules for encryption and keys. |
| `cloud_security_policy.md` | Using cloud services safely. |
| `communication_security_policy.md` | Network and email security. |
| `operations_security_policy.md` | Day-to-day IT operations: logging, malware, monitoring. |
| `change_management_policy.md` | How changes to systems are approved and tracked. |
| `secure_development_policy.md` | Writing software safely. |
| `supplier_security_policy.md` | Checking suppliers are secure. |
| `human_resource_security_policy.md` | Security before, during and after employment. |
| `mobile_device_policy.md` | Phones and laptops, remote work. |
| `clear_desk_policy.md` | Don't leave papers or unlocked screens. |
| `physical_and_environmental_security_policy.md` | Offices, doors, fire, power. |
| `incident_management_policy.md` | Rules for handling security incidents. |
| `business_continuity_policy.md` | Keeping the business running in a crisis. |
| `compliance_policy.md` | Following laws, contracts and regulations. |
| `audit_policy.md` | How internal audits are done. |

### `procedures/` — how-to steps (9 files)

| File | Simple meaning |
|---|---|
| `backup_procedure.md` | How and how often to back up and test restores. |
| `patch_management_procedure.md` | How quickly to install security updates. |
| `onboarding_offboarding_procedure.md` | What to do when someone joins or leaves. |
| `employee_training_procedure.md` | Security awareness training. |
| `business_continuity_plan.md` | What to do if the business is disrupted. |
| `disaster_recovery_plan.md` | How to restore IT systems after a disaster. |
| `management_review_template.md` | Form for the bosses' security review meeting. |
| `supplier_security_review_template.md` | Form to assess a supplier. |
| `confidentiality_agreement_template.md` | NDA (non-disclosure agreement) template. |

### `risks/`, `incidents/`, `run/`

| File | Simple meaning |
|---|---|
| `risks/risk_assessment_procedure.md` | Step-by-step method to find and score risks. |
| `risks/risks_register.md` | 10 example risks (phishing, unpatched software, AI giving wrong answers…) with likelihood, impact and treatment. |
| `incidents/incident_response_plan.md` | What to do when something goes wrong. |
| `incidents/incident_report_template.md` | Blank incident report form. |
| `incidents/incidents_log.md` | List of all incidents. |
| `run/registers/assets_register.md` | All assets (systems, data, SaaS) and owners. |
| `run/registers/suppliers_register.md` | All suppliers. |
| `run/registers/actions_register.md` | Open to-do actions from risks, audits, incidents. |
| `run/registers/ai_systems_register.md` | AI systems the company builds or uses. |
| `run/registers/emergency_contacts_register.md` | Police, cyber authority, etc. |
| `run/registers/security_feeds_register.md` | Security news sources to follow. |
| `run/logs/*.md` | Diaries: `access_review_log`, `backup_restore_test_log`, `training_log`, `audit_log`, `threat_intel_log`. |
| `run/records/examples/inc_example_001_incident_report.md` | An example filled-in incident report. |

### `checks/` — the tests (40 files, plus 10 in overlays)

Each check is a **one-line instruction** for the AI (or you) to follow. The file name tells you
which control it tests: `a08_13_...` = Annex A control 8.13; `clause_09_02_...` = Clause 9.2.

Two kinds of checks:

1. **Document checks** — only read files in this repo. Example
   `a08_13_backup_completion_check.md`: *"Read the restore-test frequency from the backup procedure,
   then check the latest entry in the backup log meets it."*
   `clause_07_05_documentation_links_integrity_check.md`: *"Check every link between documents points to a real file."*
2. **Technical checks** — look at real systems with tools. Example
   `a08_24_tls_expiry_check.md`: *"Run `openssl` on the website; pass if the certificate is valid for more than 60 days."*
   Others use `trivy`, `gitleaks`, `semgrep`, `prowler`, `h8mail`… These need a real company
   environment, so for learning they are **optional**.

### Overlays (extra standards)

| Folder | Standard | Simple meaning |
|---|---|---|
| `iso42001/` | ISO 42001 | Like ISO 27001 but for managing **AI systems** safely. |
| `en18286/` | EN 18286 | Quality system required by the **EU AI Act** for high-risk AI. |
| `nis2/recyf/` | NIS 2 / ReCyF | EU cyber-security **law**; ReCyF is France's version. |
| `aiuc-1/` | AIUC-1 | A certification for **AI agents**. |

They only add what is *extra* and link back to the ISO 27001 documents instead of copying them.

---

## 4. Software and tools I need

| Tool | Needed? | Why | How to check / install (PowerShell) |
|---|---|---|---|
| **Git for Windows** | ✅ Yes | Download the project, save history, upload to GitHub | Check: `git --version` · Install: `winget install --id Git.Git -e` |
| **GitHub account** | ✅ Yes (you have one) | Store your copy online | — |
| **VS Code** | ✅ Recommended | Read and preview Markdown nicely (`Ctrl+Shift+V`) | Check: `code --version` · Install: `winget install --id Microsoft.VisualStudioCode -e` |
| **Claude Code** | ✅ For "running" the ISMS | The AI agent that reads and operates the files | Needs a Claude Pro/Max plan or Anthropic API key. Install the **Claude Code** extension in VS Code, or use the PowerShell command below |
| Python / Node.js | ❌ No | There is no code in this project | — |
| Local AI model / GPU | ❌ No | Claude runs in the cloud | — |
| openssl, trivy, gitleaks, semgrep, prowler… | ⚪ Optional | Only for the technical checks against real systems | Skip for learning |
| pandoc | ⚪ Optional | Export a policy to Word/PDF (README tip) | `winget install --id JohnMacFarlane.Pandoc -e` |

After installing Git, tell Git who you are (once):

```powershell
git config --global user.name "Your Name"
git config --global user.email "your-github-email@example.com"
```

To install Claude Code from PowerShell (instead of the VS Code extension):

```powershell
irm https://claude.ai/install.ps1 | iex
claude --version
```

> Tip: close and re-open PowerShell after installing anything, so the new command is found.

---

## 5. How to recreate the same project on Windows

We will copy the original **with its full Git history** (302 commits, from 23 Apr 2026 to commit
`6507e6b`, by 4 author names: kriss-b, Kriss B, Christophe Bourguignat, werunthis42069).
This keeps the original authors' names in the history — the most honest form of attribution — and teaches you the
main Git commands.

### Step 5.1 — Create an empty repository on GitHub

1. Go to <https://github.com/new>.
2. Repository name: `llm-iso27001`.
3. Choose Public or Private.
4. **Do NOT** tick "Add a README", ".gitignore" or "licence" (the repo must be empty).
5. Click **Create repository**.

### Step 5.2 — Download (clone) the original project

```powershell
mkdir C:\Projects
cd C:\Projects
git clone https://github.com/kriss-b/llm-iso27001.git
cd llm-iso27001
```

`git clone` = make a full copy of a repository, including its history.

### Step 5.3 — Point the copy at YOUR GitHub repository

```powershell
git remote rename origin upstream
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/llm-iso27001.git
git remote -v
```

- A **remote** is a nickname for an online copy of the repo.
- `upstream` = the original project (so you can fetch its future updates).
- `origin` = your own copy.

`git remote -v` should show both.

### Step 5.4 — Open it in VS Code

```powershell
code .
```

Open `README.md` and press `Ctrl+Shift+V` to see the preview.

> **Alternative (simpler, less learning):** on the original GitHub page click
> **Use this template** → name it `llm-iso27001`. This copies the files but not the history.

**Do not change any files.** The goal is an exact copy.

---

## 6. How to test the project

Because there is no code, "testing" means: **(a) the copy is exact**, **(b) all links work**,
and **(c) the AI agent can operate it.**

### Test 6.1 — The copy is identical to the original

```powershell
git fetch upstream
git status
git diff upstream/main --stat
```

✅ Pass: `git status` says *"nothing to commit, working tree clean"* and `git diff` prints **nothing**.

Count the commits (should be **302**):

```powershell
git rev-list --count HEAD
```

Count the files (should be **121**):

```powershell
(Get-ChildItem -Recurse -File -Force | Where-Object { $_.FullName -notmatch '\\.git\\' }).Count
```

### Test 6.2 — All internal links work (same idea as check `clause_07_05`)

Run this in PowerShell inside the project folder:

```powershell
Get-ChildItem -Recurse -Filter *.md | ForEach-Object {
  $file = $_
  $text = Get-Content $file.FullName -Raw -Encoding UTF8
  [regex]::Matches($text, '\]\(([^)]+)\)') | ForEach-Object {
    $link = $_.Groups[1].Value
    if ($link -notmatch '^(https?:|mailto:|#)') {
      $path = ($link -split '#')[0]
      if (-not (Test-Path -LiteralPath (Join-Path $file.DirectoryName $path))) {
        "BROKEN: $($file.Name) -> $link"
      }
    }
  }
}
"Link check finished."
```

✅ Pass: only `Link check finished.` is printed (no `BROKEN:` lines).
(When checked on 27 Nov 2026, the original had 597 internal links and none were broken.)

### Test 6.3 — The SoA lists all 93 controls

```powershell
(Select-String -Path statement_of_applicability.md -Pattern '^\| A\.').Count
```

✅ Pass: prints `93`.

### Test 6.4 — "Run" the ISMS with Claude Code (the real use)

In the project folder, start Claude Code (`claude` in the terminal, or the VS Code extension) and try
these **read-only** prompts. They are from the original README:

1. `Read the whole repository and explain in simple words what it contains.`
2. `Run the check in checks/a08_13_backup_completion_check.md and tell me the result. Do not change any files.`
3. `Run the check in checks/clause_07_05_documentation_links_integrity_check.md. Do not change any files.`
4. `Run all document-only checks in the checks/ directory, skip ones that need external tools or real systems, and summarise pass/fail. Do not change any files.`
5. `What should I do next to improve our ISMS?` (just to see how it thinks — don't apply changes)

✅ Pass: Claude reads the files, follows `AGENTS.md`, and reports results.
Many checks will **fail or be "not applicable"** — that is expected, because ACME CORP is a
pretend company with empty logs. The point is that the checks *can run*.

After testing, run `git status` again — it should still be clean (nothing changed).

---

## 7. How to upload it to my GitHub account

### Step 7.1 — Push (upload)

```powershell
git push -u origin main
```

- `push` = upload your commits to GitHub.
- `-u origin main` = remember that `main` goes to `origin`, so next time just `git push`.
- The first time, a browser window will ask you to sign in to GitHub. Allow it.

### Step 7.2 — Check on GitHub

Open `https://github.com/YOUR_GITHUB_USERNAME/llm-iso27001` and confirm:

- [ ] All folders are there (`policies`, `checks`, `run`, …).
- [ ] `LICENSE.md` and `CREDITS.md` are present and unchanged.
- [ ] The **Commits** count shows the original history (302 commits by the original authors).
- [ ] `README.md` displays on the front page.

### Step 7.3 — (Optional) Add a short "About" note on GitHub

On your repo page, click the ⚙️ next to **About** and write:
*"Learning copy of kriss-b/llm-iso27001 (MIT)."* This credits the original **without changing any file**.

### Step 7.4 — Getting future updates from the original

```powershell
git fetch upstream
git log --oneline main..upstream/main     # see what is new
git merge upstream/main                   # bring it in
git push
```

### Git words cheat-sheet

| Word | Meaning |
|---|---|
| repository (repo) | A project folder tracked by Git |
| commit | A saved snapshot with a message |
| clone | Download a full copy of a repo |
| remote | Nickname for an online copy (`origin`, `upstream`) |
| push / pull / fetch | Upload / download+merge / download only |
| branch | A separate line of work (default is `main`) |
| pull request (PR) | Asking to merge one branch into another on GitHub |

---

## 8. Learning path (after the copy is uploaded)

Read in this order, one session each, and ask Claude Code to explain anything unclear:

1. `README.md` and `AGENTS.md` — what the project is and its rules.
2. `statement_of_applicability.md` — the master index.
3. `policies/isms_policy.md` — context, scope, objectives (Clauses 4–6).
4. `risks/` — how risks are scored and treated.
5. A few policies + their procedures (e.g. access control, backup).
6. `run/` — registers and logs (the evidence).
7. `checks/` — how each check proves a control works.
8. The overlays (`iso42001/`, `nis2/`, …).

---

## 9. Licence and attribution checklist

- [ ] `LICENSE.md` kept, unchanged (MIT requires the copyright notice to stay).
- [ ] `CREDITS.md` kept, unchanged (third-party projects, including AGPL-3.0 content from CISO Assistant).
- [ ] Original Git history kept (original authors visible).
- [ ] No files renamed, deleted or redesigned.

---

*Plan written 27 Nov 2026 from the reference repository at commit `6507e6b`.*
