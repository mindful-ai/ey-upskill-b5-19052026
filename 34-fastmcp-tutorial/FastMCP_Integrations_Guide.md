
# FastMCP Integrations Guide

## Supported Integrations

- VS Code
- Cursor IDE
- Claude Desktop
- LangGraph
- PostgreSQL
- Pinecone
- Ollama
- FastAPI

---

# VS Code Integration

Supported through:
- Continue.dev
- Cline
- Roo Code
- GitHub Copilot Agent Mode

Architecture:

```text
VS Code AI Agent
        ↓
     MCP Server
        ↓
 PostgreSQL/API
```

---

# Cursor IDE

Cursor supports MCP servers very well.

Example prompt:

```text
Generate API integration code using internal docs
```

Cursor:
1. calls MCP tool
2. retrieves docs
3. generates code

---

# Ollama Integration

```python
import ollama

response = ollama.chat(
    model="llama3",
    messages=[
        {
            "role": "user",
            "content": "Hello"
        }
    ]
)
```
