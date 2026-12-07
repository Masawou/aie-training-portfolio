from dotenv import load_dotenv
import anthropic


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
      response = client.messages.create(model="claude-haiku-4-5", max_tokens=100, system="AI素人として質問に回答してください", messages=allmessages)
      print(response.content[0].text)
      assistant_message = {"role":"assistant", "content":response.content[0].text}
      allmessages.append(assistant_message)
   