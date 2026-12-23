# Documentation project instructions

## About this project

- This is a documentation site built on [Mintlify](https://mintlify.com)
- Pages are MDX files with YAML frontmatter
- Configuration lives in `docs.json`

## Structure

| Folder | Content |
| --- | --- |
| `index.mdx`, `get-started/` | First call, authentication, concepts and states, testing and go-live |
| `api-basics/` | Rules shared by every endpoint: pagination, errors, retries, versions |
| `guides/` | One page per use case |
| `webhooks/` | Receive, verify, events |
| `xpendit-mcp.mdx`, `xpendit-mcp/` | Connect an AI assistant, what to ask, security. Tools and limits come from xcore's `mcp_server/` |
| `changelog.mdx` | Changelog |
| `api/` | OpenAPI spec and its Spanish overlay |

A guide has: what works at the end, requirements, diagram, steps with curl and Python, errors, what the API cannot do, endpoints used.

## Language

- Pages are in Spanish (neutral, "tú"). API field names, states and endpoints stay in English.
- Code, comments and file names of tooling are in English. Page file names and URLs are in English too, even though the content is in Spanish.

## Terminology

- "API key", not "clave de API" or "token".
- "filial" for subsidiary, "filial de pruebas" for the one used to test (never "sandbox"), "viático" for allowance, "fondo" for fund, "rendición" only when the API uses expense report.
- "contabilizado" for `accounted`, "pagado" for `paid`.

## API reference

- Generated from `api/openapi.json`. Never edit that file: it comes from xcore's `public_api/openapi.json`.
- Refresh it with `git -C ../xcore show origin/main:public_api/openapi.json | python3 scripts/sync-openapi.py`.
- Spanish titles, descriptions and group names live in `api/overlay-es.json`. The sync fails if an endpoint has no title or description.
- The sync warns when an English description changed: review the Spanish one.
- Endpoints that are not for general use are dropped by `HIDDEN_TAG` in `scripts/sync-openapi.py`, so they are not in `api/openapi.json` either.
- Every spec change that an integrator can notice adds an entry to `changelog.mdx`, dated with the release. Give it a short title in `description`, a `D mmm AAAA` label, a "Nuevo" or "Cambió" badge per block, and `rss` with the release date (the feed uses the commit date otherwise).
- URLs are `/reference/<tag>/<operationId>`, with dashes. If a tag or `operationId` is renamed, add the old URL to `redirects` in `docs.json`.
- The `/reference/...` redirects keep the links of the previous site working. Do not delete them.

## Brand

- Tokens come from the xfront design system (`designSystem/theme`). `style.css` and `docs.json` are the only places that hold them.
- Lime `#BEF152` only as a button fill or over dark backgrounds, never as text on white.

## Style

- One idea per sentence, sentence case for headings, bold for UI elements.
- State the action first. No filler, no features that do not exist yet.

## Content boundaries

- This repository is public: no API keys, customer data, internal hosts or unreleased features. Do not name a page `mcp` or `mcp/index`: Mintlify reserves `/mcp` and it answers 500.
- The MCP pages say it is read-only and list only the 12 read tools. Before a company gets `MCP_APPROVALS_ENABLED`, update them and the privacy policy. Both promise that the monitoring copy lasts 90 days at most.
- Connection steps come from Anthropic's and OpenAI's docs. Check them again before each edit.
- Every other claim comes from xcore's code or from the Svix docs. If the code does not confirm it, leave it out.
- Payload examples in `webhooks/events.mdx` have the same fields as the models in xcore's `webhooks/domain/events/payloads/`.
- Sample data: company "Comercial Andes", `example.com` emails, `en_sk_...` as the API key.
