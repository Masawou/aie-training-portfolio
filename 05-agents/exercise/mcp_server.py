from mcp.server.mcpserver import MCPServer

mcp = MCPServer('test')

PORT_TABLE = {
     ("tcp", 443): "HTTPS",
     ("tcp", 80): "HTTP",
     ("udp", 53): "DNS",
     ("tcp", 9999): "社内在庫管理システム"
}

junos = ["Juniper MX seriesのプロジェクトコードネームは車の名前となっています。", "CybertruckはMXの最新機種です。","MXのカスタムASICはtrioとよばれています"]
tanaka = ["田中さんの下の名前は賢治","田中さんの年齢は81歳","田中さんの身長は174cm"]

#list_tool()で呼び出されるために利用可能なツールとして返す一覧に含まれるために@が必要
@mcp.tool()
def get_service_name(protocol:str ,port:int) -> str:
    """PORT_TABLEからprotocol, portをKeyにServiceを返します、該当するkeyがない場合はUnknownを返します"""
    return PORT_TABLE.get((protocol, port), "Unknown")

@mcp.tool()
def search(keyword:str,) -> list:
    """Juniper MX seriesについて聞かれたら必ずこのsearchを使ってください。キーワードをもらったらjunos[]内の要素と一致するものをsearch_list[]にいれる"""
    search_list = []
    keyword_list = keyword.split()
    for x in junos:
       matched = True
       for word in keyword_list:
           if word not in x:
               matched = False
       if matched:
           search_list.append(x)
    return search_list

@mcp.tool()
def invidi_search(keyword:str,) -> list:
    """田中さんについて聞かれたら必ずこのtoolを使ってください。keywordと一致する要素をtanaka[]から探すツールです。"""
    indivi_list = []
    keyword_list = keyword.split()
    for x in tanaka:
       matched = True
       for word in keyword_list:
           if word not in x:
               matched = False
       if matched:
           indivi_list.append(x)
    return indivi_list

if __name__ == "__main__":
    mcp.run()