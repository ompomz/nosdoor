# nosdoor — 〇〇とはじめるNostr フライヤーテンプレート

**nosdoor = Nostr へのドア（入り口）。**

Nostr をまだはじめていない人が、その場でアカウントを作れるようになるための
A4横・1ページのフライヤーのテンプレートです。
左のカードでクライアントのQRから鍵ペアを作り、右のカードで解説記事へ案内します。

サンプルは「たゃとはじめるNostr」(クライアント: flowgazer / 解説: たゃの note) です。

## 使い方（AIに作ってもらうのがおすすめ）

1. このリポジトリ一式をダウンロードする
2. [PROMPT.md](PROMPT.md) のプロンプトに必要事項を埋めて、連携しているAIに送る
   （QRコード画像とスクリーンショット画像も一緒に渡す）
3. AIが `index.html` を編集して完成。印刷用PDFは下記の方法で作る

## 手動で編集する場合

`index.html` 内の「★編集ポイント」コメントの場所を書き換えてください。
画像は `assets/` に入れ、ファイル名を合わせるか `<img src>` を変更します。

- `assets/flowgazer-screenshot-v2.jpg` … 左カードのスクリーンショット
- `assets/qr-flowgazer.jpg` … 左カードのQRコード
- `assets/note-thumb.jpg` … 右カードのサムネイル
- `assets/qr-note.jpg` … 右カードのQRコード

## 印刷用PDFの作り方

```bash
pip install weasyprint pymupdf
python3 build_pdf.py index.html flyer.pdf
```

Chrome で `index.html` を開いて印刷（背景グラフィックON、A4横）でも印刷できます。

### なぜ build_pdf.py が要るの？

紙吹雪は「カードの上には乗る、でもスクリーンショットとQRの上には絶対に被らない」
というルールで配置されています。ブラウザでは CSS の z-index で実現できますが、
WeasyPrint では重ね順が効かないため、`build_pdf.py` が
「紙吹雪なしの土台」と「紙吹雪だけの層」を、画像の場所をくり抜いて合成します。
紙吹雪の位置を変えても、くり抜きは画像の実測位置から自動で計算されます。

## クレジット

- サンプルのクライアント: [flowgazer](https://ompomz.github.io/flowgazer/) by ompomz
- サンプルの解説記事: [Nostrのはじめかた](https://note.com/omks_hinori/n/n12e5c27355f4) by たゃ
- Nostrasia 2026 の会場配布用フライヤーが元になっています
