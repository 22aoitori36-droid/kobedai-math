# このリポジトリについて（Claude Code 向け）

神戸大学・文系数学の対策サイト。塾の生徒向けの静的サイトで、`index.html` 1ファイルで完結している。

## 公開状況

公開済み（2026-12-11）：https://22aoitori36-droid.github.io/kobedai-math/ （リポジトリ 22aoitori36-droid/kobedai-math、main ブランチのルート）。main に push すれば数分で反映される。

## （参考）最初の公開手順

1. `gh auth status` で GitHub にログインしているか確認する（未ログインならユーザーに `gh auth login` を案内）。
2. このフォルダで git を初期化し、最初のコミットを作る（ブランチ名は main）。
3. `gh repo create kobedai-math --public --source=. --push` でリポジトリを作って push する。
   - リポジトリ名や公開範囲（public / private）はユーザーに確認してから決める。
   - 無料プランで Pages を使うには public が必要。
4. GitHub Pages を有効にする（main ブランチのルート）:
   `gh api -X POST repos/{owner}/kobedai-math/pages -f "source[branch]=main" -f "source[path]=/"`
5. 数分後に `https://{owner}.github.io/kobedai-math/` で表示されるか確認し、URL をユーザーに伝える。

## 編集するときのルール

- ビルドツールやフレームワークは入れない。1ファイルのまま保つ。
- 見た目は「塾の配布プリント」：1段組・黒インク＋赤ペン（朱）＋蛍光ペン（strong）・角ばった罫線と囲み。角丸カード・ピル型ボタン・数字タイル・影・グラデーションは使わない（AIっぽく見えるため）。
- 数式は `\( ... \)`（インライン）と `\[ ... \]`（ディスプレイ）で書く。KaTeX の auto-render が描画する。
- HTML 内の `<` `>` は数式中でも `&lt;` `&gt;` と書く。
- 演習問題を追加・修正したら、答えの数値は必ず Python などで計算して検証する。
- 過去の入試問題の問題文はそのまま載せない（著作権）。神大の傾向に合わせたオリジナル問題にする。
- 出題傾向のデータは `<script>` 内の配列 `F`（分野×年度）と `T`（年度別テーマ）。新年度の追加はここに1行足す。
- 試験日・配点などの入試情報は年度ごとに変わるので、更新時は神戸大学受験生ナビ・募集要項で確認する。
- スマホ（幅390px前後）で横スクロールが出ないことを確認する。
