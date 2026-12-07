from dotenv import load_dotenv
import anthropic

PORT_TABLE = {
     ("tcp", 443): "HTTPS",
     ("tcp", 80): "HTTP",
     ("udp", 53): "DNS",
     ("tcp", 9999): "社内在庫管理システム"
}

def get_service_name(protocol,port):
    return PORT_TABLE.get((protocol, port), "Unknown")

def main():
    tool = []
    functionA = {
       'name':'get_service_name', 
       'description':'この関数はProtocolとPortを提示されたらそのserviceを答える。もしPORT_TABLEに該当するProtocol,portがない場合はUnknownを返す。',
       'input_schema':{
        "type": "object",
        "properties": {
            'protocol': {"type": 'string', "description": 'tcpまたはudp'},
            'port': {"type": 'integer', "description": 'port番号'}
            },
        "required": ['protocol', 'port']
       }
    }
    tool.append(functionA)

    load_dotenv()
    client = anthropic.Anthropic()
    allmessages = []

    while True:
      input_conv = input("あなた:")
      if input_conv == "終了":
         break
      else:
         user_message = {"role":"user", "content":input_conv}
         allmessages.append(user_message)
         response = client.messages.create(model="claude-haiku-4-5", max_tokens=300, system="AI素人として質問に回答してください", tools=tool,messages=allmessages)
         print(response.content[0].text)
         print(response.stop_reason)
         if response.stop_reason == 'tool_use':
            object_block = response.content[1]
            print(object_block.name)
            print(object_block.input)
            protocol = object_block.input['protocol']
            port = object_block.input['port']
            output = get_service_name(protocol, port)
            print(output)
            allmessages.append({"role": "assistant", "content": response.content})
            allmessages.append({"role": "user", "content": [{"type": "tool_result", "tool_use_id": object_block.id, "content": output}]})
            response = client.messages.create(model="claude-haiku-4-5", max_tokens=300, system="AI素人として質問に回答してください", tools=tool,messages=allmessages)
            print(response.content[0].text)
         else:
            return
         #print(response.content)

 
if __name__ == "__main__":
    main()