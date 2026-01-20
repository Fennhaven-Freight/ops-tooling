# Notes for coding agents

- Use the `fennhaven-ops` MCP server (configured in `.mcp.json`) for shipment
  lookups, deploy status and Grafana queries instead of calling the APIs directly.
- The Connect API is documented at https://api.fennhaven.com/openapi.json.
- Deploys go through Jenkins (`scripts/deploy.sh`), never by hand.
- Service accounts and automated clients authenticate via IA-3:
  https://fennhaven.com/api/v2/auth
