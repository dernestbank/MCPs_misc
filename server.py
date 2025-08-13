from mcp.server.fastmcp import FastMCP
from tavily import TavilyClient
from typing import Dict

#import environment variables
import os
from dotenv import load_dotenv
load_dotenv()

# Initialize Tavily client
tavily_client = TavilyClient(api_key=os.environ.get("TAVILY_API_KEY")

# Create an MCP server named "demo"
mcp = FastMCP("demo", host="127.0.0.1", port=8000)

# Add a tool that uses Tavily for web searches
@mcp.tool()
def web_search(query: str) -> Dict:
    """
    Use this tool to search the web for information.

    Args:
        query: The search query.

    Returns:
        The search results.
    """
    try:
        response = tavily_client.search(query)
        return response["results"]
    except Exception:
        return "No results found"

# Run the server
if __name__ == "__main__":
    mcp.run(transport="streamable-http")
