import argparse
import requests


def lookup(info_list) -> tuple:
    full_name = info_list.get('full_name', "Unknown")
    stargazers_count = info_list.get('stargazers_count', "Unknown")
    description = info_list.get('description', "Unknown")
    return full_name, stargazers_count, description


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="get API info")
    parser.add_argument('a',nargs='?')
    return parser

def api_get(url_dir: str):
    response = requests.get(f"https://api.github.com/repos/{url_dir}")
    return response

def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    api = api_get(args.a)
    code = api.status_code
    if code == 200:
        info_list = api.json()
        a,b,c = lookup(info_list)
        print(f"full_name: {a}")
        print(f"stargazers_count: {b}")
        print(f"description: {c}")
    else:
        print("status error")

if __name__ == "__main__":
    main()