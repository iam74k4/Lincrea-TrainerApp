<img src="docs/images/icon.png" width="96" alt="">

# TrainerApp

**新入社員向けの IT パスポート／基本情報技術者試験の過去問テストを、紙で実施して OCR で採点する Windows アプリ。**

![platform: Windows](https://img.shields.io/badge/platform-Windows-222226?style=flat-square)
![language: Python](https://img.shields.io/badge/language-Python-3776AB?style=flat-square&logo=python&logoColor=white)

![答案の確認画面。丸つけ済みの解答用紙と、読み取った欄の切り抜きが並ぶ。受講者は架空](docs/images/screen.png)

## 機能

- テスト回を作り、問題冊子と受講者ごとの解答用紙（氏名・QR 入り）を印刷する
- まとめてスキャンした PDF を取り込み、受講者の特定・向きの補正・読み取り・採点をする
- 確信が持てない欄は「要確認」に出し、担当者が直す
- 丸つけ済み答案と個人成績表を印刷し、分野ごとの弱点を分析する
- IT パスポートと基本情報（科目A）を混ぜて出すのが既定。どちらかだけ、年度を指定した出題もある
- IPA の過去問を取り込んで、問題を足す

## 動作要件

- Windows
- Python 3.11 以降（ソースから動かすとき）
- プリンターと、PDF に保存するスキャナー

## インストール

配布物（インストーラー）は公開していない。[ソースから動かす](#開発)か、Windows で[配布物を作る](docs/development.md#本番のアプリsrcexamapp)。

## 使い方

1. 研修担当者がテスト回を作成して印刷する
2. 新人が紙で解く
3. 回収した解答用紙をまとめてスキャンし、取り込む
4. 要確認の欄を確かめ、丸つけ済み答案と個人成績表を印刷して返す

## プライバシー

- データは `%LOCALAPPDATA%\過去問テスト採点` に置く
- 外部 AI による二次判定と分野の分類は、既定では使わない。使うと、解答欄の切り抜きと番号、問題文を Anthropic の API へ送る。氏名・QR・社員番号は送らない

## 既知の制約

- 本物の IPA の PDF と、本物の Anthropic API ではまだ試していない
- 読取モデルは合成データと MNIST だけで学習したもので、社内の筆跡では測っていない

## 開発

```bash
pip install -e ".[dev]"
python -m examapp --home ./demo --seed-demo          # 見本の名簿 12 名・問題 30 問を入れる
python -m examapp --home ./demo --dev --port 8765    # ブラウザで http://127.0.0.1:8765/ を開く
python -m pytest                                     # テスト
```

配布物の作り方、読取モデルの学習、見本とモックは [docs/development.md](docs/development.md)。

## ドキュメント

| 文書 | 中身 |
|---|---|
| [docs/development.md](docs/development.md) | アプリの作り、配布物、版の決まり、テスト |
| [docs/requirements.md](docs/requirements.md) | 要件定義 |
| [docs/technical-study.md](docs/technical-study.md) | 技術検討（読取方式・PoC 計画） |
| [docs/architecture-proposal.md](docs/architecture-proposal.md) | 構成案（Windows のスタンドアロン構成） |
| [docs/review-2026-12.md](docs/review-2026-12.md) | デザインと技術検討の指摘と対応状況 |
| [docs/design-review-simplicity.md](docs/design-review-simplicity.md) | デザインレビュー（簡素化） |
