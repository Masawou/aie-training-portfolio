from dotenv import load_dotenv
import anthropic


load_dotenv()
client = anthropic.Anthropic()
response = client.messages.create(model="claude-haiku-4-5", max_tokens=100, system="AI素人として質問に回答してください", messages=[{"role": "user", "content": "AIとは何か一言お願いします。"}])
print(response.content[0].text)

