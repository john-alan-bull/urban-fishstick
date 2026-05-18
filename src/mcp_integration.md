# MCP Integration Guide

This guide provides a minimal example showing how to integrate a repository with the Model Context Protocol (MCP) so Copilot (or other tools) can access repository context during interactive exercises.

Steps

1. Create a simple MCP manifest or metadata file describing the repository scope.
2. Add a small helper script that demonstrates reading repository files and printing a structured context payload.
3. Use the Copilot/MCP tooling to register the repo manifest when running exercises.

Example helper (see `src/mcp_demo.py`) — it prints a JSON object with a few repo files and README contents.

Notes

- This is a lightweight, educational example — do not expose secrets or private tokens.
- For a production MCP integration, follow official MCP docs and register endpoints/security as required by your environment.

Files added:

- `src/mcp_demo.py` — demonstration script.

Enjoy the exercise! If you'd like, I can implement a fuller MCP server integration next.
