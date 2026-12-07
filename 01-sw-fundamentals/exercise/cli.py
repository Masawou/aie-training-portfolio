"""Protocol/port lookup CLI.

Usage:
    python cli.py <protocol> <port>

Example:
    python cli.py tcp 443
    -> HTTPS
"""
import argparse

# TODO: (protocol, port) -> service name の辞書を作る。
# 例: ("tcp", 443): "HTTPS", ("tcp", 80): "HTTP", ("udp", 53): "DNS" など
# 自分が知っているプロトコルを好きなだけ追加してよい（GTP関連とか入れても面白いはず）
PORT_TABLE = {
     ("tcp", 443): "HTTPS",
     ("tcp", 80): "HTTP",
     ("udp", 53): "DNS"
}


def lookup(protocol: str, port: int) -> str:
    """protocolとportからサービス名を返す。見つからなければ "Unknown"。"""
    # TODO: 実装する
    return PORT_TABLE.get((protocol, port), "Unknown")

def build_parser() -> argparse.ArgumentParser:
    # TODO: argparse.ArgumentParser を組み立てる。
    # 引数: protocol (str), port (int) の2つの位置引数を受け取る
    parser = argparse.ArgumentParser(description="return service name using protocol and port num")
    parser.add_argument('protocol',nargs='?', help="udp or tcp")
    parser.add_argument('port', nargs='?', type=int, help="port number")
    parser.add_argument('--list', action='store_true')
    return parser

def list_all() -> list[str]:
    lines = []
    for (protocol, port), service in PORT_TABLE.items():
        service_set=f'protcol:{protocol}, port:{port}, service:{service}'
        lines.append(service_set)
    return lines

def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if args.list:
        lines = list_all()
        print(*lines, sep='\n')
    else:
        # TODO: lookup() を呼んで結果を print する
        result= lookup(args.protocol, args.port)
        print(result)

if __name__ == "__main__":
    main()
