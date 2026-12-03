# Hatch listener: working notes for Claude

Passive listening for incubation trays: an offline signal lab, synthetic recordings, fixture drawings and a prospective Muscovy hatch-window study. Stage: Concept. Repo holds `PLAN.md` (the plan and study design) and `study/farm-sheet.md` (printable sheet for recording a hatch). Next: an offline sound lab tested on synthetic recordings.

Live page: https://oasisagritech.org/products/hatch/ (source in `oasisagritech-site/public/products/hatch/`; its kit copies `farm-sheet.md`, so keep the two in step).

Read `README.md` and `PLAN.md` first.

## Owner and priorities (all Oasis Agritech projects)

- Owner: Hicham Haddad (GitHub `oasisagritech`). He is not a programmer: explain in plain
  words and lead with what it means on the farm.
- Projects are for Egyptian farms, built cheap and simple first, offline, with no paid cloud services.
  Each product has a live page and build kit on https://oasisagritech.org.
- Ask before anything public or outward: merging or pushing to `main`, deploying the website,
  buying anything.
- Commit email: `227237375+oasisagritech@users.noreply.github.com`. Never commit the personal email.

## Where things live

| What | Where |
|---|---|
| This repo on this PC | `C:\Users\hadda\code\oasis-hatch-listener` |
| Live website source (deployed) | `C:\Users\hadda\code\oasisagritech-site`, Cloudflare Worker `oasis-agritech-project-catalog`, `npm run deploy` |
| Website pull request #2 (older copy of the site) | `oasisagritech/oasisagritech-website`. It predates Drumline, PivotEye, Hatch and newer products: merging and deploying it as-is would remove them from the live site |
| Other products | oasis-chicken-sounds-monitoring, oasis-fish-monitoring, ptadsp-observation-tools, oasis-drumline, oasis-camel-curd-optics, oasis-wool-ridge, oasis-kid-call, oasis-pivoteye (local folder `pivoteye`), all under `C:\Users\hadda\code\` |

Cloud "project threads" on claude.ai also work on these repos and open pull requests from
`claude/project-thread-*` branches. Check open PRs before changing the same files.
