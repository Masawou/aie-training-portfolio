"""cli.py のテスト。`pytest` で実行する。"""
from cli import lookup

# TODO: 最低3ケース書く。
# ヒント: 1) 存在する組み合わせが正しく引けるか
#        2) 別の存在する組み合わせも引けるか（辞書を1件だけで済ませていないか確認）
#        3) 存在しない組み合わせで "Unknown" が返るか


def test_known_port_returns_service_name():
    assert lookup("tcp", 443) == "HTTPS"


def test_another_known_port():
    assert lookup("udp", 53) == "DNS"

def test_unknown_port_returns_unknown():
    assert lookup("tcp", 8080) =="Unknown"
