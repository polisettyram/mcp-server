# Trip Splitter MCP Server

A Python-based Model Context Protocol (MCP) server for managing shared trip expenses, group members, and expense settlements through AI assistants.

Built with **Python, FastMCP, SQLite, PostgreSQL, and MCP**, this project allows users to interact with trip-management functionality using natural language through Claude Desktop.

## Features

- **Trip Management** – Manage shared trip information.
- **Member Management** – Add and manage members in a trip.
- **Expense Management** – Track shared trip expenses.
- **Expense Splitting** – Support shared expense calculations.
- **Currency Conversion** – Currency conversion functionality.
- **Persistent Storage** – Database integration for storing trip and expense information.
- **AI Integration** – Connect the MCP server to Claude Desktop.
- **MCP Tools** – Expose trip-management operations as tools that AI assistants can use.

## Tech Stack

- Python 3.13+
- Model Context Protocol (MCP)
- FastMCP
- SQLite
- PostgreSQL
- psycopg
- uv
- Claude Desktop

## Project Structure

```text
trip-split-mcp/
│
├── src/
│   └── trip_splitter/
│       ├── __init__.py
│       ├── domain.py
│       ├── fx.py
│       ├── server.py
│       └── storage.py
│
├── data/
├── .gitignore
├── .python-version
├── README.md
├── pyproject.toml
└── uv.lock
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/polisettyram/mcp-server.git
cd mcp-server
```

### 2. Install dependencies

Install `uv` if it is not already installed:

```bash
pip install uv
```

Then install the project dependencies:

```bash
uv sync
```

### 3. Run the MCP server

```bash
uv run trip-splitter
```

## Claude Desktop Integration

This MCP server is integrated with **Claude Desktop**, allowing Claude to discover and use the tools exposed by the server.

Add the following configuration to your Claude Desktop configuration file:

**macOS configuration path:**

```text
~/Library/Application Support/Claude/claude_desktop_config.json
```

Add the following entry inside the `mcpServers` object:

```json
{
  "trip-splitter": {
    "command": "/path/to/uv",
    "args": [
      "--directory",
      "/path/to/trip-split-mcp",
      "run",
      "trip-splitter"
    ]
  }
}
```

Replace the paths with your actual `uv` executable and project directory paths.

Restart Claude Desktop after saving the configuration.

Once connected, Claude Desktop can discover and invoke the Trip Splitter MCP tools.

## Testing

The MCP server was tested using:

- **MCP Inspector** – To inspect available tools and test tool execution.
- **Claude Desktop** – To verify MCP integration and tool discovery.

## Learning Outcomes

Through this project, I explored:

- Building MCP servers using Python and FastMCP.
- Exposing application functionality as MCP tools.
- Connecting custom MCP servers to AI assistants.
- Working with database persistence.
- Managing Python projects and dependencies using `uv`.

## Author

**Ram Sai**

GitHub: https://github.com/polisettyram

