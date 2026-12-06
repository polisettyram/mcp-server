from fastmcp import FastMCP
mcp = FastMCP("Trip Splitter")


@mcp.tool
def hello(name: str) -> str:
    """Use this when you want to check that the Trip Splitter server is running."""
    return f"Hello, {name}! Trip Splitter server is running."


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
  