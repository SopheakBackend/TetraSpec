# TetraSpec MCP & GitHub Integration Setup Guide

This guide explains how to set up Model Context Protocol (MCP) and GitHub MCP integration for TetraSpec Version 2.

## Prerequisites

1. **Node.js** installed on your system (required to run the official GitHub MCP server via npx).
2. **Python MCP SDK** installed:
   ```bash
   pip install mcp
   ```
3. **GitHub Personal Access Token (PAT)**:
   - Go to GitHub settings -> Developer settings -> Personal access tokens (Classic or Fine-grained).
   - Generate a token with `repo` scope (full control of private repositories).

---

## Configuration

1. **Environment Variable**:
   Set your GitHub token in your shell environment before opening VS Code or Claude Desktop:
   - **Windows PowerShell**:
     ```powershell
     $env:GITHUB_TOKEN="your_github_pat_here"
     ```
   - **Linux / macOS**:
     ```bash
     export GITHUB_TOKEN="your_github_pat_here"
     ```
   *(You can also use `.env.example` as a template for local environment management).*

2. **mcp.json**:
   The workspace root includes `mcp.json`, which automatically registers two MCP servers:
   - **tetraspec**: Runs `MCP/tetraspec_server.py` to expose local project resources and scaffolding/scanning tools.
   - **github**: Runs `@modelcontextprotocol/server-github` to provide automated git branching, committing, pushing, and Pull Request creation.

---

## Usage with AI Agents

When your agent runs with MCP active:
- Local scaffolding (`/tetraspec-newProject`), scanning (`/tetraspec-scanProject`), and state management can be queried via native MCP resources (`tetraspec://projects`, `tetraspec://spec/...`).
- When scaffolding or archiving projects, agents can utilize GitHub MCP tools to automatically commit generated code from `Backend/` or `Frontend/` and open Pull Requests directly on GitHub.
