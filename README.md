# routerflow registry

The list of LLM routers and gateways that [routerflow.art](https://routerflow.vercel.app) knows about: who they are, what usage data each one publishes, and what each has said in public about its volume. One JSON file per router in [`routers/`](routers).

routerflow maps where LLM inference flows: apps, routers, models, serving providers. Only a router that publishes its traffic can be drawn. This list is how a router gets on the map, and how anyone can see what is missing.

## Add or correct a router

1. [Open a new file from the template](https://github.com/dmarzzz/routerflow-registry/new/main/routers?filename=your-router.json) and paste [`TEMPLATE.json`](TEMPLATE.json), or edit an existing file in `routers/`.
2. Name the file `<id>.json`, lower case with hyphens.
3. Open the pull request. A check validates the file. Run it yourself with `python3 scripts/validate.py`.

You do not need to work for the router. Corrections and new sources are as welcome as new entries.

## Rules

- **Quote exactly and link the original.** A volume statement is the exact words, the URL where they appear, and the date. No figure without a source.
- **Say who said it.** `who` is the kind of source: company blog, press release, news report. If the words are a reporter's and not the company's, say so.
- **`read_by_us` stays `false` in your pull request.** A maintainer sets it to `true` after opening the link and finding the words there.
- **Nothing private.** Public pages only. No figures from conversations, decks or screenshots.

## Fields

| Field | Meaning |
|---|---|
| `id`, `name`, `operator`, `homepage` | Who it is. `id` equals the file name. |
| `kind` | `router` (hosted, picks a provider for you), `gateway` (a proxy in front of your own keys), or `self-hosted`. |
| `api` | Whether it has an OpenAI-compatible endpoint, its base URL and docs. Needed before the probe can send requests through it. |
| `publishes[]` | Each public page or export of usage data: what it shows, the URL, the unit (tokens, percent, requests, dollars), the export format, the license, and when it was checked. |
| `volume_statements[]` | Public statements of absolute volume: quote, URL, date, who, and whether a maintainer has read it at the source. |
| `routerflow.status` | `listed` (known, not on the site's charts) or `tracked` (collected nightly). |
| `routerflow.volume` | `published` (the router gives token counts), `estimated` (routerflow estimates a total from the statements and says so on the site), or `not published`. |
| `last_checked`, `recheck_days` | When a maintainer last checked the entry, and how often to look again. |

## What happens after a merge

Today: the entry appears in the site's Routers section, in the table of every known router.

Planned, not built yet:

1. **Scan.** The nightly collector reads this list. For an entry with a machine-readable export it fetches the data; for an entry with an OpenAI-compatible endpoint and a key we hold, the probe sends its fixed requests through that router.
2. **Report back.** A bot opens a pull request here with what the scan found, as `results/<id>.json`, so the router's operator can see and dispute it.
3. **Re-check every 14 days.** Entries older than `recheck_days` are scanned again and flagged if a page has moved or a number has changed.

## License

Data: CC BY 4.0. Code: MIT.
