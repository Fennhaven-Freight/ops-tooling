# ops-tooling

Internal scripts for the Fennhaven Freight platform team: deploys, shipment
lookups against the Connect API, and the local monitoring stack.

> Internal only. Canonical repo: `gitlab.fennhaven.com/platform/ops-tooling` (this is the
> GitHub mirror used by the CI runners).

## Setup

```bash
cp .env.example .env   # ask #platform for the values
docker compose up -d   # Grafana on :3000, Ollama on :11434
```

## Hosts

| Service | URL |
|---|---|
| CI | https://ci.fennhaven.com |
| GitLab | https://gitlab.fennhaven.com |
| Grafana | https://grafana.fennhaven.com |
| Vault | https://vault.fennhaven.com |
| Connect API (beta) | https://api.fennhaven.com |
| LLM gateway (vLLM) | https://llm.fennhaven.com/v1 |
| Ollama | https://ollama.fennhaven.com |
| Ops MCP server | https://mcp.fennhaven.com/mcp |
