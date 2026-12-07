# Kaoru Yoshida の個人サイト

英語中心の1ページのアカデミックサイトです。公開用の HTML、CSS、SVG、ナビゲーション用 JavaScript は `docs/` にあります。本文はすべて初期 HTML に含まれます。

## ローカルで見る

Python 3.9 以上で、プロジェクトのディレクトリから実行します。追加パッケージは不要です。

```sh
python build.py
python -m http.server 8000 --bind 127.0.0.1 --directory docs
```

ブラウザで [ローカルプレビュー](http://127.0.0.1:8000/) を開きます。サーバーは Ctrl+C で終了します。`docs/index.html` を直接開いても閲覧できます。

## 内容を編集する

| 編集箇所                 | 対象                                                  |
| ------------------------ | ----------------------------------------------------- |
| `profile.html`           | Aboutの自己紹介・所属・卒業予定、ページタイトルと説明 |
| `build.py` の `contacts` | 研究キーワードの下に並ぶ連絡先アイコンとリンク先      |
| `content.json`           | News、Publications、公開URL                           |
| `docs/assets/site.css`   | 余白、文字サイズ、色、スマートフォン表示              |

変更後は `python build.py` を実行し、ブラウザを再読み込みします。生成された `docs/index.html` もソースと一緒に保存してください。アクセントカラーは `docs/assets/site.css` の `--accent`（現在は `#4D648D`）で設定します。

- **News** は `news` 配列に `month`（YYYY-MM）と `text` を追加します。新しい月から最大5件を表示します。ReFineGraspの記事はワークショップが開かれた2026年10月に掲載しています。
- **Publications** は新しい順に並べます。`title` に題名、`authors` に確認済みの著者順、`venue` に発表先、`kind` に成果の種別を設定します。著者順が確定していない場合は配列を空にできます。ワークショップポスターには `Workshop poster` と明記します。
- `sources/main (2).tex` は書誌情報と関連リンクの参照元です。元写真と履歴書原稿はローカル保管用の `sources/` にまとめ、Gitの追跡対象から除外しています。

## 素材を追加する

サイトで使う素材は `docs/assets/` にまとめます。HTMLと `content.json` には、配信ルートの `docs/` から見た `assets/ファイル名` を指定します。

- **プロフィール写真** は `docs/assets/profile.webp` に置き、HTMLを再生成します。JPEG・PNGにも対応し、`profile.webp`、`profile.jpg`、`profile.png` の順に選びます。表示比率は 232:260 です。顔が中央に入る縦長の写真が適しています。写真がない場合はKYのモノグラムを使います。
- **Publicationsの画像** は省略しています。再掲載する場合は `docs/assets/` に画像を置き、該当項目に `image`、`imageAlt`、`imageSize`（元画像の幅・高さの配列）を設定します。
- **CV** は `docs/assets/Kaoru_Yoshida_CV.pdf` を差し替えます。公開用PDFがあると、アイコン列の右端に「CV (PDF)」が表示されます。現在のPDFはサイト掲載の経歴をまとめた公開用抜粋です。
- **Poster / Video / Code など** は `links` に `{"label": "Poster", "url": "assets/poster.pdf"}` の形で追加します。実在する公開用ファイルか確認済みの HTTPS URL を指定します。生成時にローカルファイルの存在を検査します。

連絡先と発表資料には [Bootstrap Icons v1.13.1](https://github.com/twbs/icons/tree/v1.13.1) のSVGを使用しています。配色をサイトに合わせ、[MITライセンス](docs/assets/icons/LICENSE.txt) を同梱しています。資料リンクの `icon` は任意で、`docs/assets/icons/` 内のSVG名を拡張子なしで指定します。英字書体は[Roboto](https://github.com/google/fonts/tree/main/ofl/roboto)のラテン文字サブセットを同梱しています。[フォントライセンス](docs/assets/fonts/OFL.txt)

## GitHub Pages に公開する際の手順

1. HTMLを再生成し、`docs/` の中をローカルで確認します。
2. 公開する段階で、`docs/` を含む変更を対象のGitHubリポジトリのブランチにコミットし、プッシュします。
3. リポジトリの **Settings → Pages → Build and deployment** で **Deploy from a branch** を選びます。そのブランチと **/docs** を指定し、保存します。
4. Pages に表示された正式な公開URLを `content.json` の `publicUrl` に設定し、再生成・反映します。これにより canonical と OGP が初期HTMLに入ります。

すべての内部リソースは文書相対パスです。ユーザーサイトの `/` とプロジェクトサイトの `/<repository>/` のどちらでも、配置先のディレクトリが自動的に base path になります。`publicUrl` にはリポジトリ部分を含む実際のサイトURLを入力します。リポジトリ名の変更や専用のビルドサービスは不要です。

[GitHub Pages の公開元を設定する公式手順](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
