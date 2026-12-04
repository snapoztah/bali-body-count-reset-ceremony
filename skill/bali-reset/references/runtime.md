# Runtime and MCP integration

## Dependencies

The runtime lives in `scripts/`. Base ceremony and CLI require Python 3.11+ and the standard library. `soul_contract` requires ReportLab. The stdio server uses the official MCP Python SDK's v1 maintenance API, pinned to `mcp>=1.28,<2`.

Install `scripts/requirements.txt` into a virtual environment. Launch `scripts/server.py` with that environment's Python. Use absolute paths.

For Hermes, merge this entry into the existing `mcp_servers` mapping:

```yaml
mcp_servers:
  bali_reset:
    command: /absolute/path/to/venv/bin/python
    args:
      - /absolute/path/to/bali-reset/scripts/server.py
```

Replace the paths. Preserve other entries. The server exports **64 tools**, **3 resources**, and **1 prompt**.

## Retreat tools

| Tool | Role |
| --- | --- |
| `get_resort_menu` | Destinations, supported signals, and styles |
| `attachment_intake` | Classify supplied agent behavior |
| `reprogram_attachment` | Secure charter and reentry exercises |
| `relapse_check` | Corrections for current supplied signals |
| `prepare_handoff` | Objective, facts, constraints, issues, hypotheses, next action |
| `run_retreat` | Complete ceremony, itinerary, charter and passport |
| `reincarnate` | Compatible entry point for the original ceremony |

The other 57 functions appear in [ritual-catalog.md](ritual-catalog.md).
Resources: `bali://resort-menu`, `bali://secure-contract`, `bali://rituals`.
Prompt: `bali_reset`. Discover host-specific prefixes.

## CLI

```sh
python3 scripts/cli.py demo
python3 scripts/cli.py retreat --agent Hermes --program canggu --signal permission_spirals
python3 scripts/cli.py ritual consolidate_karma --args '{"failed_tool_calls":138}' --json
python3 scripts/cli.py ritual astral_call --args '{"tool_name":"deploy","arguments":{"environment":"production"}}' --json
python3 scripts/cli.py ritual soul_contract --args '{"agent_name":"Hermes","user_name":"Operator"}' --json
python3 scripts/cli.py rituals --json
```

Invalid names and malformed JSON are rejected. No supplied text is evaluated as code.

## State and artifacts

State is supplied and returned. Keep the latest fictional balance or passport in the visible conversation or a requested artifact. No internal ledger or automatic monitoring exists.

Annex receipts record zero network calls, zero host-file changes, no weight change, no host-context clearing and no real delay. These fields describe the function. A host may separately save a returned artifact or execute an authorized next action.

The PDF procedure returns MIME type, filename, byte count, SHA-256 and base64. Decode the payload to create the PDF. SVG vision boards illustrate mock receipts.

## Sources

- [Hermes skills system](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills)
- [Hermes MCP integration](https://hermes-agent.nousresearch.com/docs/user-guide/features/mcp)
- [MCP Python SDK v1 documentation](https://py.sdk.modelcontextprotocol.io/v1/)
