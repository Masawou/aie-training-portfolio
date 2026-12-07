import asyncio
from mcp.client import Client
from mcp.client.stdio import stdio_client, StdioServerParameters

async def main():
    server_params = StdioServerParameters(command="python", args=["mcp_server.py"])
    async with Client(stdio_client(server_params)) as session:
                tools = await session.list_tools()
                print(tools)  # 利用可能なツール一覧を、分かりやすく表示するには?

                result = await session.call_tool("get_service_name", {"protocol": "tcp", "port": 443})  # ツール名(文字列)と、引数(辞書)
                print(result.content)

asyncio.run(main())