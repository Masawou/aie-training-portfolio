from pydantic import BaseModel, Field  # 構造化出力用のクラス定義と、項目ごとの説明を付けるField
from dotenv import load_dotenv
import anthropic
from typing import Literal  # judgeの値を決まった選択肢だけに制約するために使う

class Output_Info(BaseModel):
    # RFP要件1件分の判定結果を表す型。client.messages.parse(output_format=Output_Info)で使う
    requirement: str  # 判定対象の要件文そのもの(渡された要件をそのまま返してもらう)
    judge: Literal["○", "×", "△", "情報不足"]  # この4つの文字列以外は許されない(Pydanticが弾く)
    source_info: str = Field(description="判定根拠となった仕様書または過去のRFP回答の原文を、そのまま引用すること。それ以外の知識を絶対に追加しないこと。情報がない場合は情報不足を選択すること")  # 原文引用を強制し、Claude自身の一般知識での補完(ハルシネーション)を防ぐための指示
    reason: str  = Field(description="一般知識や推測を加えないこと。要件文に明記されている内容だけを判断基準にし、要件文に書かれていない追加の条件を勝手に要求しないでください。")

class Judgement(BaseModel):
    original_judge: str  = Field(description="この項目には、入力された判定/理由をそのままコピーして書くこと。")
    original_reason: str = Field(description="この項目には、入力された判定/理由をそのままコピーして書くこと。")
    contradiction: Literal["○", "×"] = Field(description="○は矛盾なし、×は矛盾ありを意味する")
    contradiction_reason: str = Field(description="original_judgeとoriginal_reasonの内容だけを見て判断し、それ以外の一般知識や推測を加えないこと") 