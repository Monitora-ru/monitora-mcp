# n8n

1. Add an **AI Agent** node with your chat model.
2. Attach an **MCP Client Tool** to it:
   - Endpoint: `https://app.monitora.ru/api/mcp`
   - Server transport: HTTP Streamable
   - Authentication: Bearer, token `mk_live_…` (create it in Monitora → «AI-агенты и API»)
   - Tools to include: all, or only the read-only ones (`list_runs`, `get_run`, `get_analytics`, `query_listings`, `get_listing`, `get_reviews`, `export_run`) if the workflow should not start runs.
3. Prompt example: *"Check run 1234: list listings cheaper than similar ones and return title, price, gap and URL as JSON."*

Without an agent, use the plain **HTTP Request** node against the REST API — see `examples/` and the [OpenAPI spec](https://app.monitora.ru/api/v1/openapi.json). Webhooks notify n8n when a run finishes or a watch snapshot changes.

Ready-made workflow (webhook → signature check → new listings and price cuts appended to Google Sheets): [examples/n8n](../examples/n8n/).
