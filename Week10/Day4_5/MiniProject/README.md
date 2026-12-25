# Week 10 Day 4–5 Mini-Project: MCP + Agents AI Integration in Gemini

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/simonlivson/DI_Bootcamp/blob/main/Week10/Day4_5/MiniProject/mini_project_mcp_agents_gemini.ipynb)

## Overview — "Workspace Assistant"
This mini-project demonstrates **real multi-server Model Context Protocol (MCP) composition** with a **Google Gemini** agent powered by **LangGraph** and **`langchain-mcp-adapters`**.

Instead of hard-coding tool calls, the Gemini agent dynamically discovers and chooses tools across **three live stdio MCP servers**:
1. **`filesystem`** (third-party Node.js MCP server: `@modelcontextprotocol/server-filesystem`) — lists and reads files inside a sample workspace repository.
2. **`git`** (third-party Python MCP server: `mcp-server-git`) — inspects real Git commit history (`git_log`), repository status (`git_status`), and diffs.
3. **`custom_ops`** (custom FastMCP server in `custom_mcp_server.py`) — exposes three custom workspace tools:
   - `ping()` — health check
   - `summarize_lines(lines)` — counts total lines, non-empty lines, word count, and returns a key bullet summary
   - `audit_markdown_headings(markdown_text)` — extracts ATX Markdown headings and counts document sections

## Files in This Folder
- `mini_project_mcp_agents_gemini.ipynb` — Executed end-to-end Jupyter / Google Colab notebook with visible multi-server tool discovery, live Gemini orchestration traces, error handling, and reflection.
- `custom_mcp_server.py` — Standalone custom FastMCP stdio server (`custom_ops`).
- `README.md` — Project overview, Colab launch link, and local setup instructions.

## Run in Google Colab
1. Click the **Open In Colab** badge above (or open `https://colab.research.google.com/github/simonlivson/DI_Bootcamp/blob/main/Week10/Day4_5/MiniProject/mini_project_mcp_agents_gemini.ipynb`).
2. Add your `GOOGLE_API_KEY` (or `GEMINI_API_KEY`) to Colab Secrets (left sidebar key icon).
3. Run all cells top to bottom.

## Run Locally
```bash
git clone https://github.com/simonlivson/DI_Bootcamp.git
cd DI_Bootcamp/Week10/Day4_5/MiniProject

python3 -m venv .venv
source .venv/bin/activate
pip install "langchain>=0.3" "langgraph>=0.2" "langchain-google-genai>=2.0" "google-genai>=1.0" "langchain-mcp-adapters==0.2.1" "nest_asyncio" "mcp==1.25.0" "mcp-server-git" "ipykernel"

# Ensure Node.js and npm are available for @modelcontextprotocol/server-filesystem
node -v && npm -v

export GOOGLE_API_KEY="your-gemini-api-key"
jupyter notebook mini_project_mcp_agents_gemini.ipynb
```
