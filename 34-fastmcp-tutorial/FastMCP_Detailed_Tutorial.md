
# FastMCP Detailed Tutorial

## What is FastMCP?

FastMCP is a Python framework for building MCP (Model Context Protocol) servers quickly.

MCP allows AI assistants and agents to connect to:
- databases
- APIs
- tools
- filesystems
- enterprise applications
- vector databases
- automation workflows

FastMCP simplifies MCP server development using Python decorators and automatic schema generation.

---

# Installation

```bash
pip install fastmcp
```

---

# Minimal FastMCP Server

## server.py

```python
from fastmcp import FastMCP

mcp = FastMCP("Demo Server")

@mcp.tool
def add(a: int, b: int) -> int:
    return a + b

@mcp.tool
def greet(name: str) -> str:
    return f"Hello {name}"

if __name__ == "__main__":
    mcp.run()
```
