# 第1回: 開発環境とGitワークフロー、そして最初のCLIツール

## なぜここから始めるか

Applied AI Engineerは「思いついたら数時間でプロトタイプを客先に見せる」仕事です。そのためには、
コードを書く前の「環境構築」と「バージョン管理」が体に染み付いている必要があります。
BGPのセッションを立てる前にインターフェースとASを設定するのと同じで、ここをすっ飛ばすと後で必ず詰まります。

## 1. Python仮想環境 (venv)

プロジェクトごとに依存関係を分離する仕組みです。VRF（Virtual Routing and Forwarding）を思い浮かべてください。
グローバルルーティングテーブルを汚さずに、プロジェクトごとに独立した「ルーティングテーブル（＝パッケージ環境）」を持つ、というイメージです。

```bash
cd ~/dev/aie-training/01-sw-fundamentals/exercise
python3 -m venv .venv
source .venv/bin/activate   # プロンプトの先頭に (.venv) がつく
pip install pytest
```

`.venv` はgitにコミットしません（後述の `.gitignore` で除外します）。

## 2. Gitワークフローの基本

すでに触ったことがあるかもしれませんが、以下のサイクルを体に染み込ませます。

```bash
git status          # 今何が変わっているか確認する（BGPのshow route summaryに近い）
git add <file>       # ステージングエリアに追加（コミット候補にする）
git commit -m "..."  # スナップショットを確定
git log --oneline    # 履歴確認
git diff             # まだstageしていない変更内容
```

**ルール: 1コミット = 1つの意味のある変更。** 「動くようになった」「テストを追加した」のように、後から見て意味が分かる単位で切ります。

## 3. 今日の演習: ポート番号ルックアップCLI

`exercise/` ディレクトリに雛形を用意しました。あなたの得意分野（プロトコル）を題材にした、小さなコマンドラインツールを作ります。

**要件:**
- `python cli.py tcp 443` → `HTTPS` のように、プロトコル名とポート番号から名称を引けるCLIツールを作る
- 存在しない組み合わせなら `Unknown` を返す
- `argparse` を使う（Pythonの標準的なCLI引数パーサ）
- `pytest` でテストを最低3ケース書く

`exercise/cli.py` と `exercise/test_cli.py` に `# TODO` を残してあります。**私が書くのではなく、あなたが埋めてください。** 分からない箇所があれば、そこで質問してもらえれば解説します。

## 完了の目安

1. `.venv` を作ってactivateできる
2. `cli.py` が動く（`python cli.py tcp 443` で `HTTPS` と表示される）
3. `pytest` でテストが全部通る
4. git commitが3〜5個くらいに分かれている（一気に全部commitではなく、意味のある単位で）
5. `.gitignore` で `.venv/` と `__pycache__/` を除外している

終わったら教えてください。コードを一緒にレビューして、次のトピック（Python実践: 型ヒント・パッケージング）に進みます。
