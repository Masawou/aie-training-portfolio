import voyageai  # Voyage AIのembedding API
from dotenv import load_dotenv

# Voyage AIとの疎通確認だけを行った、一番最初の実験ファイル。本物のembeddingがどんな形で返るかを確認した

load_dotenv()  # .envからVOYAGE_API_KEYを読み込む

vo = voyageai.Client()  # クライアント作成(APIキーは自動で環境変数から読まれる)
testlist = ["IEEE 802.1Q準拠。最大4094 VLANまで対応。", "2Uハーフラックサイズ。", "SNMPv3、NETCONF/YANGに対応。ZTP(Zero Touch Provisioning)をDHCPオプション経由でサポート。"]
result = vo.embed(testlist, model="voyage-4-large")  # 3件まとめてembedding化(順番はtestlistと対応)
info_result = result.embeddings  # 実際のベクトル(数値のリストのリスト)を取り出す
print(info_result)  # 1000次元以上の数値が3件分表示される
