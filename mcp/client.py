class MCPClient:

    def __init__(
        self,
        server_url
    ):

        self.server_url = server_url

    def execute(
        self,
        tool_name,
        payload
    ):

        return {

            "tool":
                tool_name,

            "result":
                "success",

            "payload":
                payload
        }