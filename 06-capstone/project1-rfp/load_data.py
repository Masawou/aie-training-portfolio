# data/*.mdから、pipeline.pyが使うtestlist/requirements相当のリストを組み立てる読み込み処理

import os

cdir = os.path.dirname(__file__)

def load_product_spec():
    # product_spec.md: "## 見出し"の直後の1行が本文、というセクション形式
    specdir = os.path.join(cdir, "data/product_spec.md")
    with open(specdir) as f:
       lines = f.readlines()
    req_lines = []
    for x in lines:
        check_line = x.strip()  # 行末の改行文字を除去
        if check_line != "" and not check_line.startswith("#"):
            # 空行でも見出し行(#/##)でもない行だけが、セクションの本文
            req_lines.append(check_line)
        else:
            pass
    return req_lines

def load_past_qa():
    # past_rfp_qa.md: "**質問**: ..." の直後に "**回答**: ..." が来るペア形式
    rfpdir = os.path.join(cdir, "data/past_rfp_qa.md")
    with open(rfpdir) as f:
        past_qa = f.readlines()
    past_qa_lines = []
    current_question = ""  # 直前に見た質問行を一時的に覚えておく(フラグ変数と同じ考え方)
    for x in past_qa:
        check_past_qa = x.strip()
        if check_past_qa.startswith("**質問**"):
            current_question = check_past_qa
        elif check_past_qa.startswith("**回答**"):
            # 覚えておいた質問と、今の回答を連結して1エントリにする
            past_qa_lines.append(current_question + check_past_qa)
        else:
            pass
    return past_qa_lines

def load_new_requirements():
    # new_requirements.md: "1. 要件文"のような番号付きリスト形式
    recdir = os.path.join(cdir, "data/new_requirements.md")
    with open(recdir) as f:
        new_req_lines = f.readlines()
    requirement_lines = []
    for x in new_req_lines:
        check_req_lines = x.strip()
        if check_req_lines != "" and not check_req_lines.startswith("#"):
            # ". "(ピリオド+スペース)で1回だけ区切り、番号部分を捨てて要件文だけを取り出す
            requirement_lines.append(check_req_lines.split(". ", 1)[1])
        else:
            pass
    return requirement_lines

if __name__ == "__main__":
    # このファイルを直接実行したときだけ動く、動作確認用のコード
    print(load_product_spec())
    print(load_past_qa())
    print(load_new_requirements())
