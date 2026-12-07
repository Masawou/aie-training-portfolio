from pydantic import BaseModel
from dotenv import load_dotenv
import anthropic

class ProtocolInfo(BaseModel):
    protocol: str
    port: int
    service: str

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
      response = client.messages.parse(model="claude-haiku-4-5", max_tokens=100, system="AI素人として質問に回答してください", messages=allmessages,output_format=ProtocolInfo)
      print(response.parsed_output)
      print(response.parsed_output.protocol)
      assistant_message = {"role":"assistant", "content":response.content[0].text}
      allmessages.append(assistant_message)
   