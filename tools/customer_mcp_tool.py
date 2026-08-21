from mcp.client import MCPClient


mcp = MCPClient(
    "localhost"
)


def get_customer_data(
    customer_id
):

    return mcp.execute(
        "customer_lookup",
        {
            "customer_id":
            customer_id
        }
    )