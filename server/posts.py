import requests
from mcp.server.fastmcp import FastMCP
mcp=FastMCP("This is for API calling and testing purpose")

@mcp.tool()
def get_all_posts() -> list:
    """Fetch all posts from JSONPlaceholder."""

    url = "https://jsonplaceholder.typicode.com/posts"

    response = requests.get(url, timeout=10)

    response.raise_for_status()

    return response.json()

@mcp.tool()
def get_post(post_id: int) -> dict:
    """Fetch a post by its ID from JSONPlaceholder."""

    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    response = requests.get(url, timeout=10)

    response.raise_for_status()

    return response.json()
@mcp.tool()
def search_posts(keyword:str)->list:
    """Search posts by keyword in title or body from JSONPLaceholder."""
    url="https://jsonplaceholder.typicode.com/posts"
    response=requests.get(url,timeout=10)
    response.raise_for_status()
    posts=response.json()
    return [post for post in posts if keyword.lower() in post["title"].lower() or keyword.lower() in post["body"].lower()]
if __name__ == "__main__":
    mcp.run()