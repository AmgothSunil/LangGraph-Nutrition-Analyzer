import os
import sys
import warnings
import logging
import requests
from dotenv import load_dotenv
from fastmcp import FastMCP
from langchain_community.utilities import WikipediaAPIWrapper

# Suppress Windows asyncio connection cleanup errors (harmless but noisy)
# These occur when connections are closed abruptly and asyncio tries to clean up
if sys.platform == 'win32':
    # Filter out the specific ConnectionResetError from asyncio callbacks
    logging.getLogger('asyncio').setLevel(logging.ERROR)

# Initialize FastMCP
mcp = FastMCP(name="Nutrition Info")

# Load env from .env if present (important for running from n8n / different shells)
load_dotenv(override=True)

NUTRITIONIX_APP_ID = os.getenv("NUTRITIONIX_APP_ID")
NUTRITIONIX_API_KEY = os.getenv("NUTRITIONIX_API_KEY")

@mcp.tool()
def nutrition_fetch(
    query: str | None = None,
    chatInput: str | None = None,
    # n8n MCP metadata fields (sent automatically by some nodes)
    sessionId: str | None = None,
    action: str | None = None,
    toolCallId: str | None = None,
) -> dict:
    """Fetch nutrition info from Nutritionix.

    Accepts either:
    - `query` (normal MCP/LangChain usage)
    - `chatInput` (n8n convention)
    """
    try:
        # Re-read env at call time (helps when env/.env changes and keeps n8n deployments predictable)
        app_id = (os.getenv("NUTRITIONIX_APP_ID") or "").strip()
        api_key = (os.getenv("NUTRITIONIX_API_KEY") or "").strip()

        if not app_id or not api_key:
            return {
                "error": "Missing Nutritionix credentials.",
                "details": (
                    "Set NUTRITIONIX_APP_ID and NUTRITIONIX_API_KEY in your environment (or .env) "
                    "for the MCP server process, then restart the server."
                ),
            }

        q = (chatInput or query or "").strip()

        if not q:
            return {
                "error": "Missing input. Provide `query` (or `chatInput` for n8n), e.g. 'nutrition of 1 kg chicken'."
            }

        headers = {
            "x-app-id": app_id,
            "x-app-key": api_key,
            "Content-Type": "application/json",
        }

        resp = requests.post(
            "https://trackapi.nutritionix.com/v2/natural/nutrients",
            headers=headers,
            json={"query": q},
            timeout=10
        )

        if resp.status_code == 200:
            return resp.json()

        # Nutritionix errors often come back as JSON, but not always
        try:
            details = resp.json()
        except Exception:
            details = resp.text
        return {"error": f"Nutritionix API error: {resp.status_code}", "details": details}

  
    except Exception as e:
        return {"error": str(e)}
        


@mcp.tool(description="Fetch data via wikipedia api")
def wiki_search(
    query: str | None = None,
    chatInput: str | None = None,
    # n8n MCP metadata fields (sent automatically by some nodes)
    sessionId: str | None = None,
    action: str | None = None,
    toolCallId: str | None = None,
) -> str:
    """Search Wikipedia for information"""
    try:
        q = (query or chatInput or "").strip()
        if not q:
            return "Missing input. Provide `query` (or `chatInput` for n8n)."
        wiki_wrapper = WikipediaAPIWrapper()
        return wiki_wrapper.run(q)
    except Exception as e:
        return f"Wikipedia search error: {str(e)}"

if __name__ == "__main__":
    
    mcp.run(transport="streamable-http")
    
    