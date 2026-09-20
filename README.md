# routerflow registry

A registry of LLM routers and gateways: who they are, how to reach their API, and where their public data lives. One JSON file per router in [`routers/`](routers). It is the list [routerflow.art](https://routerflow.vercel.app) works from.

It is a registry and nothing more. No traffic figures, no quotes, no estimates: those belong to whoever measures, with their sources, not here.

## Add or correct a router

1. [Open a new file from the template](https://github.com/dmarzzz/routerflow-registry/new/main/routers?filename=your-router.json) and paste [`TEMPLATE.json`](TEMPLATE.json), or edit an existing file in `routers/`.
2. Name the file `<id>.json`, lower case with hyphens.
3. Open the pull request. A check validates the file. Run it yourself with `python3 scripts/validate.py`.

You do not need to work for the router. Public pages only.

## Fields

| Field | Meaning |
|---|---|
| `id`, `name`, `operator`, `homepage` | Who it is. `id` equals the file name. |
| `kind` | `router` (hosted, picks a provider for you), `gateway` (a proxy in front of your own keys), or `self-hosted`. |
| `api` | Whether it has an OpenAI-compatible endpoint, its base URL, and its docs. |
| `public_data[]` | Each public page or export of usage or measurement data: what it shows, the URL, the format (json, csv, html, none), the license. |
| `contact` | Where to reach the operator about its entry. Optional. |
| `status` | `tracked` (routerflow collects its public data) or `listed` (known, not collected). Set by maintainers. |
| `added`, `last_checked` | When the entry was added and when a maintainer last checked it. `null` means nobody has checked it yet. |

## License

Data: CC BY 4.0. Code: MIT.
