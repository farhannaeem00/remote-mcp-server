# Simple Calculator MCP Server

A small Python project demonstrating how to expose tools and a resource through the [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) using FastMCP and Streamable HTTP.

> **Project scope:** This repository is a learning/demo MCP server, not a production-ready public service. It currently provides two simple tools and one informational resource.

## Features

- **`Add_Numbers`** — returns the sum of two integers.
- **`Generate_Random`** — returns a random integer within an inclusive minimum/maximum range.
- **`info://serve`** — exposes server metadata as a JSON resource.
- **Streamable HTTP transport** — serves the MCP endpoint locally at `http://localhost:8000/mcp`.

## Technology

- Python 3.14+
- FastMCP
- MCP Python client SDK
- uv for environment and dependency management

## Requirements

- Python 3.14 or later
- [uv](https://docs.astral.sh/uv/)

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/farhannaeem00/remote-mcp-server.git
   cd remote-mcp-server
   ```

2. Install the project dependencies:

   ```bash
   uv sync
   ```

3. Start the MCP server:

   ```bash
   uv run python main.py
   ```

The server listens on `localhost:8000`. The Streamable HTTP MCP endpoint is:

```text
http://localhost:8000/mcp
```

Keep the server process running while connecting an MCP client.

## Test with the included client

In a second terminal, from the project directory, run:

```bash
uv run python test_client.py
```

The example client initializes an MCP session and lists the tools exposed by the server.

## Available MCP capabilities

| Capability | Name | Purpose |
|---|---|---|
| Tool | `Add_Numbers` | Add two integers |
| Tool | `Generate_Random` | Generate an integer between the supplied bounds |
| Resource | `info://serve` | Read server name, version, description, and available tools |

Example tool inputs:

```json
{
  "a": 12,
  "b": 8
}
```

```json
{
  "min": 1,
  "max": 100
}
```

## Configuration and security

The server currently binds to `localhost` and does not implement authentication or authorization. This is appropriate for local experimentation, not for exposing the service directly to an untrusted network.

Before deploying or tunneling it for remote access, add an appropriate authentication and authorization layer, restrict network access, configure transport security, and review the MCP host/client security guidance. Do not expose this demo endpoint publicly as-is.

## Project structure

```text
remote-mcp-server/
├── main.py          # FastMCP server, tools, and resource
├── test_client.py   # Example Streamable HTTP MCP client
├── pyproject.toml   # Project metadata and dependencies
├── uv.lock          # Locked dependency versions
└── README.md
```

## Current limitations

- The tools are demonstration utilities; there are no external integrations or persistent data.
- The included client is a basic connection/list-tools example, not a comprehensive automated test suite.
- Authentication, authorization, rate limiting, observability, and production deployment configuration are not included.

## Author

**Farhan Naeem**

- GitHub: [@farhannaeem00](https://github.com/farhannaeem00)
- LinkedIn: [Farhan Naeem](https://www.linkedin.com/in/farhan-naeem-297bb1373)

---

Built as a hands-on project to explore MCP tools, resources, and Streamable HTTP communication.
