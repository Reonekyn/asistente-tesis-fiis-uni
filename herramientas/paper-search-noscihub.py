"""Launcher for openags/paper-search-mcp with Sci-Hub disabled.

- Removes the `download_scihub` tool so clients never see it.
- Replaces SciHubFetcher so `download_with_fallback(use_scihub=True)` cannot reach Sci-Hub.
Everything else (open-access search and download) is unchanged.
"""
from paper_search_mcp import server


class _SciHubDisabled:
    def __init__(self, *args, **kwargs):
        pass

    def download_pdf(self, *args, **kwargs):
        return None


server.SciHubFetcher = _SciHubDisabled
server.mcp.remove_tool("download_scihub")

if __name__ == "__main__":
    server.main()
