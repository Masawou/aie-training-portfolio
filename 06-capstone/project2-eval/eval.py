import sys
sys.path.append("../project1-rfp")  # project1-rfpを検索対象パスに追加(コピーせず本物を評価するため)

from pipeline import judge_one, testlist, requirements, check_contradiction, recheck  # 評価対象の本物のシステム
from search_embed import embed_corpus
from ground_truth import judge as ground_truth_judge  # 人間が用意した正解(要件→期待される判定)
from dotenv import load_dotenv
import anthropic

corpus_embeddings = embed_corpus(testlist)  # 検索対象の埋め込みを1回だけ計算(全要件・全繰り返しで使い回す)
load_dotenv()
client = anthropic.Anthropic()  # クライアントも1回だけ作って使い回す

for requirement in requirements:  # 外側のループ: どの要件かを1つずつ処理
    correct = 0
    contradiction_number = 0
    for i in range(5):  # 内側のループ: 同じ要件を5回繰り返し判定させる(LLMの出力ブレを測るため)
        result, check_result = recheck(requirement, corpus_embeddings, testlist, client)
        if check_result.contradiction  == "×":
            print(result)
            contradiction_number += 1
        if result.judge == ground_truth_judge[requirement]:
             correct += 1
    print(requirement, correct, "/5")  # この要件が5回中何回正解したか
    print(contradiction_number,"/5")