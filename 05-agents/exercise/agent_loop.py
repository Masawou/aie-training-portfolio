from dotenv import load_dotenv
import anthropic
import asyncio
from mcp.client import Client        # MCPサーバーに接続するためのクライアント
from mcp.client.stdio import stdio_client, StdioServerParameters

def adjust(content):
    # Claudeの response.content や、MCPの call_tool の結果(result.content)は、
    # どちらも「TextBlock/ToolUseBlockなどが混ざった、長さが変わるリスト」という同じ形をしている。
    # なので中身を1個ずつ見て、type が "text" のものだけテキストを取り出す。
    get_list = []
    for x in content:
        if x.type == "text":
            get_list.append(x.text)
        else:
            pass
    # 全部見終わってもテキストが無かった場合(ツール呼び出しだけだった場合)は空文字を返す
    get_list_toge = ",".join(get_list)
    return get_list_toge


async def using_tool(response, allmessages, client, tool, session):
    # Claudeがツールを使いたいと言っている間(stop_reasonがtool_use)、繰り返し処理する
    while response.stop_reason == 'tool_use':
        for x in response.content:
            if x.type == "tool_use":
                # x.name(ツール名)とx.input(引数)を、そのままMCPサーバーに投げて実行してもらう。
                # get_service_nameのような具体的な関数名は、ここには一切登場しない(汎用的な呼び出し)
                result = await session.call_tool(x.name, x.input)
                print(x.input)
                print(result.content)
                output = adjust(result.content)
                print(output)
                # ここまでのClaudeの発言(ツールを呼びたいという意思表示)を会話履歴に追加
                allmessages.append({"role": "assistant", "content": response.content})
                # ツールの実行結果を、tool_useのidと紐付けて会話履歴に追加
                allmessages.append({"role": "user", "content": [{"type": "tool_result", "tool_use_id": x.id, "content": output}]})

                # ツールの結果を渡した上で、Claudeにもう一度答えてもらう
                response = client.messages.create(model="claude-haiku-4-5", max_tokens=300, system="AI素人として質問に回答してください", tools=tool, messages=allmessages)
            else:
                pass
    # ツールが要らなくなった(通常の回答が返ってきた)、または最初から不要だった場合の最終responseを返す
    return response


async def main():
    load_dotenv()
    client = anthropic.Anthropic()
    allmessages = []

    # MCPサーバー(mcp_server.pyのmcpインスタンス)に接続。チャットが終わるまでこの接続を保持する
    server_params = StdioServerParameters(command="python", args=["mcp_server.py"])
    async with Client(stdio_client(server_params)) as session:

        # サーバーが持っているツールの一覧を自動取得(input_schemaを手書きしない)
        tools_result = await session.list_tools()
        tool = []
        for t in tools_result.tools:
            # Tool オブジェクトの name/description/input_schema は、
            # Anthropicのtools=が要求する辞書の形とそのまま一致している
            tool.append({"name": t.name, "description": t.description, "input_schema": t.input_schema})

        while True:
            input_conv = input("あなた:")
            if input_conv == "終了":
                break
            else:
                user_message = {"role": "user", "content": input_conv}
                allmessages.append(user_message)

                # 1回目の呼び出し。ツールが必要かどうかも含めてClaudeに判断してもらう
                response = client.messages.create(model="claude-haiku-4-5", max_tokens=300, system="ツールが必要な場合は、説明を挟まず直接ツールを呼び出してください", tools=tool, messages=allmessages)
                print(adjust(response.content))
                print(response.stop_reason)

                # ツールが必要だった場合、using_toolの中で(何回でも)処理してもらい、最終的なresponseを受け取る
                response = await using_tool(response, allmessages, client, tool, session)
                print(adjust(response.content))


if __name__ == "__main__":
    asyncio.run(main())
