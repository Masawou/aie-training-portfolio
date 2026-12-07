from similarity import cosine_similarity  # 自作のコサイン類似度計算
import voyageai  # Voyage AIのembedding API用SDK
from dotenv import load_dotenv  # .envからAPIキーを読み込む

def embed_corpus(documents):
    # documents(文字列のリスト)を丸ごとembedding化する。仕様書側は毎回変わらないので、これは1回だけ呼べば良い
    load_dotenv()
    vo = voyageai.Client()  # VOYAGE_API_KEYを自動で読みに行く
    result = vo.embed(documents, model="voyage-4-large")  # documentsと同じ順番でベクトルが返ってくる
    return result.embeddings  # ベクトルのリストだけを取り出して返す(オブジェクトのままでは呼び出し側で扱いにくいので)

def query_calc(query, corpus_embeddings, documents):
    # query(検索したい要件)を、embed_corpus()済みのcorpus_embeddingsの中から一番近いものを探す
    load_dotenv()
    vo = voyageai.Client()
    query_result = vo.embed([query], model="voyage-4-large")  # embed()は常にリストを要求するので[query]と渡す
    query_vector = query_result.embeddings[0]  # 1件しか渡していないので、0番目を取り出せば中身が取れる

    best_score = -1  # ここまでで一番良かった類似度(まだ何も見ていない状態を表す、あり得ない低い値)
    best_doc = None  # ここまでで一番良かった文書(まだ無い)
    for i in range(len(documents)):
        score = cosine_similarity(query_vector, corpus_embeddings[i])  # queryとi番目の文書のベクトルを比較
        if score > best_score:  # 今までの最高より良ければ
            best_score = score  # 記録を更新
            best_doc = documents[i]
        else:
            pass
    return best_doc, best_score  # 一番近かった文書と、その類似度を両方返す(閾値の判断はeval側に委ねる)

def query_topk(query, corpus_embeddings, documents, k):
    load_dotenv()
    vo = voyageai.Client()
    query_result = vo.embed([query], model="voyage-4-large")  # embed()は常にリストを要求するので[query]と渡す
    query_vector = query_result.embeddings[0] 
    scored = []
    for i in range(len(documents)):
        score = cosine_similarity(query_vector, corpus_embeddings[i])
        scored.append((score, documents[i]))
    scored = sorted(scored, reverse=True)
    return scored[:k]


if __name__ == "__main__":
    # このファイルを直接実行したときだけ動く、動作確認用のコード(importされたときは実行されない)
    testlist = ["最大40Gbpsまでサポート(ベストエフォート、条件によりスループットは変動)",
            "IPv6フルサポート。IPv4/IPv6デュアルスタック運用、およびIPv6シングルスタック運用の両方で実績あり。",
            "2系統のホットスワップ対応電源ユニットを標準搭載。片系障害時も無停止で運用継続可能。",
            "IEEE 802.1Q準拠。最大4094 VLANまで対応。",
            "IPsec VPN(AES-256)をハードウェアオフロードでサポート。MACsec(IEEE 802.1AE)は現行モデルでは非対応。",
            "2Uハーフラックサイズ。",
            "SNMPv3、NETCONF/YANGに対応。ZTP(Zero Touch Provisioning)をDHCPオプション経由でサポート。",
            "標準保守期間は5年。延長保守契約により最大10年まで保守延長が可能(別途契約)。"
            ]
    corpus_embeddings = embed_corpus(testlist)  # 仕様書8件分のベクトルを1回だけ計算
    doc, score = query_calc("IEEE 802.1AE(MACsec)による回線暗号化に対応すること", corpus_embeddings, testlist)
    #print(doc, score)  # 一番近かった文書とその類似度を確認
    print(query_topk("スループットは40Gbps以上を保証すること", corpus_embeddings, testlist, 5))
