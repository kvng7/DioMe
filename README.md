# DioMe — Automation Tools (3D Printing, Automotive & Dev)

Open-source collection of lightweight Python scripts and utilities to automate repetitive workflows across:
- **3D Printing:** CLI helpers for Bambu Studio slicing and print cost calculators.
- **Automotive:** Scripts and helpers for diagnostics logging and restoration project tracking.
- **Development:** General-purpose automation and local productivity scripts.

## Structure
- `bambu_mcp.py` — MCP server to open and slice `.stl` / `.3mf` files via Bambu Studio CLI.
- `calc_custo_3d.py` — Simple CLI calculator for filament and energy costs.

## Requirements
- Python 3.10+
- Optional: `pip install mcp` (for the Bambu Studio MCP server)
