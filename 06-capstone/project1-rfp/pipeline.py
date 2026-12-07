from search_embed import embed_corpus, query_calc  # 検索(embedding+コサイン類似度)
from structures import Output_Info, Judgement  # 判定結果の型
from dotenv import load_dotenv
import anthropic
from load_data import load_product_spec, load_past_qa, load_new_requirements


# 検索対象(RAGの知識源)。product_spec.md由来の8件 + past_rfp_qa.md由来の5件、計13件
testlist =  load_product_spec() + load_past_qa()

# 判定対象のRFP技術要件、8件(new_requirements.md由来)
requirements = load_new_requirements()

def judge_one(requirement, corpus_embeddings, testlist, client):
    # 1件の要件について、検索→判定を通しで行う。project2-evalから繰り返し呼び出せるように関数化している
    doc, score = query_calc(requirement, corpus_embeddings, testlist)  # 一番近い仕様/過去回答を自動検索
    allmessages = []
    # 要件と検索結果を1つの文章にまとめてClaudeに渡す(手動コピペしていた部分を自動化)
    user_message = {"role":"user", "content":f"要件:{requirement}。仕様:{doc}"}
    allmessages.append(user_message)
    response = client.messages.parse(
        model="claude-haiku-4-5",
        max_tokens=1000,
        # role(専門家として振る舞え)ではなく制約(渡された情報だけを使え)を重視した内容。
        # 「NW技術者として」にすると、Claude自身の一般知識が混ざりハルシネーションが起きた実例があったため
        system="あなたはRFP要件の判定者です。提供された情報のみに基づいて判定してください。一般知識で情報を補完しないでください。要件文に明記されている内容だけを判断基準にし、要件文に書かれていない追加の条件を勝手に要求しないでください。",
        messages=allmessages,
        output_format=Output_Info
    )
    return response.parsed_output  # 既にOutput_Infoのインスタンスなので、そのままreturnするだけでよい

def check_contradiction(judge, reason, client):
    allmessages = []
    user_message= {"role":"user", "content":f"判定:{judge}。理由:{reason}"}
    allmessages.append(user_message)
    response = client.messages.parse(
            model="claude-haiku-4-5",
            max_tokens=1000,
            system="あなたは与えられた情報を比較して矛盾がないかを調べる係です。提供された情報のみに基づいて判定してください。一般知識で情報を補完しないでください。",
            messages=allmessages,
            output_format=Judgement
        )
    return response.parsed_output 

def recheck(requirement, corpus_embeddings, testlist, client):
    for _ in range(2):
        result = judge_one(requirement, corpus_embeddings, testlist, client)
        check_result = check_contradiction(result.judge, result.reason, client)
        if check_result.contradiction == "○":
            return result, check_result
        else:
            pass
    return result, check_result
        

if __name__ == "__main__":
    # このファイルを直接実行したときだけ動く(project2-evalからimportされたときは、ここは実行されない)
    results = [] #結果を入れる空リストを作成
    load_dotenv() #APIキー取得
    client = anthropic.Anthropic()  # クライアントは全件で使い回すので、ループの外で1回だけ作る
    corpus_embeddings = embed_corpus(testlist)  # 仕様/過去回答13件分のベクトルも、ここで1回だけ計算
    for requirement in requirements:
        results.append(judge_one(requirement, corpus_embeddings, testlist, client))

    # レポート形式で1件ずつ表示
    for x in results:
        print("要件: " + x.requirement)
        print("判定: " + x.judge)
        print("諸元: " + x.source_info)
        print("理由: " + x.reason)
