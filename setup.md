# MCP-CAD Setup

## Install mcp-cad in a virtual environment

```bash
cd /Users/<username>/Documents/OpenSCAD/tp-81
python3 -m venv .venv
source .venv/bin/activate

# Install mcp-cad with MCP dependency (editable mode)
pip install -e "/Users/<username>/Documents/repos/mcp-cad[mcp]"
```

The `-e` flag installs in "editable" mode, so changes to mcp-cad source are reflected immediately without reinstalling.

## Configure Claude Code

Create a `.mcp.json` file in this folder:

```json
{
  "mcpServers": {
    "mcp-cad": {
      "command": "/Users/<username>/Documents/OpenSCAD/tp-81/.venv/bin/mcp-cad",
      "args": []
    }
  }
}
```

### Alternative: Using Python directly

```json
{
  "mcpServers": {
    "mcp-cad": {
      "command": "/Users/<username>/Documents/OpenSCAD/tp-81/.venv/bin/python",
      "args": ["-m", "mcp_cad"]
    }
  }
}
```

This alternative is useful for:
- **Debugging** - Easier to add flags like `-u` (unbuffered output) or `-W` (warnings)
- **Troubleshooting** - Bypasses the script entry point if it's not installed correctly
- **Explicitness** - Makes it clear which Python interpreter is being used

For most cases, the simpler script approach works fine.
