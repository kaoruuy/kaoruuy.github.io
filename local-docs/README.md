# Kaoru Yoshida の個人サイト

ロボティクスの研究関心と発表を紹介する英語の個人サイトです。About、News、Publications の順に掲載しています。[公開サイト](https://kaoruuy.github.io/)

## ローカルで見る

Python 3.9 以上を使います。リポジトリのルートで次のコマンドを実行してください。

```sh
python build.py
python -m http.server 8000 --bind 127.0.0.1 --directory docs
```

[ローカルプレビュー](http://127.0.0.1:8000/) を開きます。サーバーを起動したまま更新するときは、別のターミナルで `python build.py` を実行してページを再読み込みします。サーバーは Ctrl+C で終了します。

## 編集するファイル

`build.py` は `profile.html` と `content.json` を読み込み、公開用の `docs/index.html` を生成します。`docs/index.html` を直接編集すると次のビルドで上書きされます。

| 更新する内容 | 編集箇所 |
| --- | --- |
| 自己紹介、研究キーワード、メンターのリンク、RISS動画、タブのタイトル | [profile.html](../profile.html) |
| NewsとPublications | [content.json](../content.json) の `news` と `publications` |
| 連絡先アイコンとリンク先 | [build.py](../build.py) の `contacts` |
| 色、余白、スマートフォン表示 | [site.css](../docs/assets/site.css)。アクセントカラーは `--accent` |
| プロフィール写真 | [profile.webp](../docs/assets/profile.webp)。WebP、JPG、PNGの順に `profile` という名前の画像を探し、写真がなければKYのモノグラムを表示 |
| CV | [Kaoru_Yoshida_CV.pdf](../docs/assets/Kaoru_Yoshida_CV.pdf)。同名で差し替えるとアイコン列の右端から開ける |
| タブのアイコン | [snowflake.svg](../docs/assets/snowflake.svg) |

### News

`news` に `month`（例 `2026-10`）と英文の `text` を追加します。新しい月から最大5件を表示し、同じ月の項目は配列の順に並びます。日付の意味を補足するときは `dateNote` を使います。ReFineGraspの採択記事では `Workshop` を指定し、2026年10月が開催月であることを示しています。

### Publications

`publications` は配列の順に表示します。新しい成果を先頭に追加し、`title`、`authors`、`venue`、`kind` に題名・著者・発表先・成果の種別を記入します。著者順が未確認なら `authors` は空配列にできます。ワークショップポスターの `kind` には `Workshop poster` を使います。

- 発表資料は `links` に `label` と `url` を指定します。外部資料はHTTPSのURL、手元の資料は `docs/` からの相対パスを使います。RISSの研究動画は自己紹介に掲載しています。
- 研究画像を掲載する場合はファイルを `docs/assets/` に置き、該当する成果に `image`、`imageAlt`、`imageSize`（幅と高さの配列）を追加します。

元写真と履歴書のLaTeX原稿はローカルの `sources/` に保管します。このフォルダはGitの追跡対象外です。追加予定の資料と確認事項は [TODO.md](../TODO.md) にまとめています。

## 公開サイトに反映する

1. サイトを編集したら `python build.py` を実行し、ローカルプレビューで変更箇所を確認します。
2. `git status --short` で差分を確認し、編集したソース、生成した `docs/index.html`、追加・差し替えた素材をコミットします。
3. `git push origin main` を実行します。デプロイが成功したら公開サイトを再読み込みします。[デプロイ履歴](https://github.com/kaoruuy/kaoruuy.github.io/actions)

GitHub Pagesの公開元は `main` ブランチの `/docs` です。公開先を移す場合は `content.json` の `publicUrl` を更新して再ビルドすると、canonicalとOGPにも新しいURLが反映されます。[Pages設定](https://github.com/kaoruuy/kaoruuy.github.io/settings/pages)

## 使用素材

連絡先・発表資料のアイコンは Bootstrap Icons v1.13.1、英字フォントは Roboto を使用しています。[アイコンのMITライセンス](../docs/assets/icons/LICENSE.txt) · [フォントのOFLライセンス](../docs/assets/fonts/OFL.txt)
