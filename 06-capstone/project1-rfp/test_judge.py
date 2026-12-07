from pydantic import BaseModel, Field  # このファイルでは未使用(Output_Info側で使っている)、importの整理は未実施
from dotenv import load_dotenv
import anthropic
from typing import Literal  # このファイルでは未使用
from structures import Output_Info  # 判定結果の型

# Module 4のstructured_output.pyと同じ要領で、判定ロジック単体を手動検証するための初期の実験ファイル。
# 検索(自動化)は行わず、要件と仕様文を両方手で書いてClaudeに渡している。今はpipeline.pyに役目を譲っている

load_dotenv()
client = anthropic.Anthropic()
allmessages = []
# 要件と仕様を「要件:...。仕様:...」という1つの文章にまとめて手動で用意(自動検索が無い頃の名残)
input_message = "要件:IEEE 802.1AE(MACsec)による回線暗号化に対応すること。仕様:IPsec VPN(AES-256)をハードウェアオフロードでサポート。MACsec(IEEE 802.1AE)は現行モデルでは非対応。"
user_message = {"role":"user", "content":input_message}
allmessages.append(user_message)
response = client.messages.parse(model="claude-haiku-4-5", max_tokens=1000, system="NW技術者として回答してください", messages=allmessages, output_format=Output_Info)
print(response.parsed_output)  # 構造化された判定結果(Output_Info)を表示
assistant_message = {"role":"assistant", "content":response.content[0].text}  # 会話を続ける想定は無いため未使用
allmessages.append(assistant_message)
