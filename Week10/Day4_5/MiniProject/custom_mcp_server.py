"""Custom FastMCP stdio server (custom_ops) for the Workspace Assistant mini-project."""

# Import FastMCP from standalone fastmcp when available, or fall back to the official MCP SDK.
try:
    from fastmcp import FastMCP
except Exception:
    from mcp.server.fastmcp import FastMCP

# Create the named FastMCP server instance that clients connect to over stdio.
custom_ops_server = FastMCP("custom_ops")


@custom_ops_server.tool()
def ping() -> dict:
    """Return a simple health-check payload confirming the custom_ops server is running."""
    health_response = {
        "status": "ok",
        "server": "custom_ops",
        "message": "custom_ops FastMCP server is healthy and ready to handle requests.",
    }
    return health_response


@custom_ops_server.tool()
def summarize_lines(lines: list[str]) -> dict:
    """Count total lines, non-empty lines, word count, and return a short bullet summary."""
    non_empty_lines = [
        line_text.strip()
        for line_text in lines
        if isinstance(line_text, str) and line_text.strip()
    ]
    total_word_count = 0
    for cleaned_line in non_empty_lines:
        total_word_count += len(cleaned_line.split())
    key_bullet_summary = [f"- {cleaned_line}" for cleaned_line in non_empty_lines[:5]]
    return {
        "total_lines_received": len(lines),
        "non_empty_line_count": len(non_empty_lines),
        "total_word_count": total_word_count,
        "key_bullets": key_bullet_summary,
        "is_empty_input": len(non_empty_lines) == 0,
    }
    # By-hand helper version (without list comprehensions):
    # cleaned_items = []
    # word_total = 0
    # for raw_line in lines:
    #     trimmed_line = raw_line.strip()
    #     if trimmed_line != "":
    #         cleaned_items.append(trimmed_line)
    #         word_total = word_total + len(trimmed_line.split())


@custom_ops_server.tool()
def audit_markdown_headings(markdown_text: str) -> dict:
    """Extract all Markdown headings (#, ##, ###, ...) and count document sections."""
    if not isinstance(markdown_text, str) or not markdown_text.strip():
        return {
            "total_heading_count": 0,
            "has_top_level_h1": False,
            "section_counts_by_level": {},
            "headings": [],
            "warning": "Empty markdown_text received; no headings to audit.",
        }
    extracted_headings = []
    section_counts_by_level = {}
    has_top_level_h1 = False
    for line_number, raw_line in enumerate(markdown_text.splitlines(), start=1):
        stripped_line = raw_line.strip()
        if stripped_line.startswith("#"):
            hash_prefix = stripped_line.split(" ", 1)[0]
            if all(character == "#" for character in hash_prefix) and 1 <= len(hash_prefix) <= 6:
                heading_level = len(hash_prefix)
                heading_title = stripped_line[heading_level:].strip()
                if heading_title:
                    level_label = f"H{heading_level}"
                    extracted_headings.append({"line_number": line_number, "level": level_label, "title": heading_title})
                    section_counts_by_level[level_label] = section_counts_by_level.get(level_label, 0) + 1
                    if heading_level == 1:
                        has_top_level_h1 = True
    return {
        "total_heading_count": len(extracted_headings),
        "has_top_level_h1": has_top_level_h1,
        "section_counts_by_level": section_counts_by_level,
        "headings": extracted_headings,
    }


if __name__ == "__main__":
    custom_ops_server.run(transport="stdio")
