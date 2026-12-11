# このリポジトリについて（Claude Code 向け）

神戸大学・文系数学の対策サイト。塾の**高2生**向け（2026年12月時点の高2＝令和10年度・2028年入試）。静的サイトで、`index.html` 1ファイルで完結している。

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
- 演習問題を追加・修正したら、答えの数値は必ず Python で計算して検証する。検証スクリプトは `verify/`（分野ごと）にあり、assert を足して実行する。最後に `python verify/lint.py` で書式チェック。
- 演習問題は `<div id="probs">` 内の `<article class="prob" data-id data-f data-lv data-min data-theme>`（307題）。中身は `.q`（問題）・`.ans[data-k=hint]`・`.ans[data-k=sol]`（答／方針／解答／解説／よくあるミス）。見出し「問N」・ボタンは JS が付ける。`data-f` は10分野のどれか（`|` で複数）、`data-lv` は 基本／標準／やや難。進捗は data-id をキーに localStorage に保存しているので、既存の data-id は変えない。
- 数式は表示された問題・開いた解答だけ KaTeX で描画している（107題を一度に描画すると重いため）。
- 過去の入試問題の問題文はそのまま載せない（著作権）。神戸大学の傾向に合わせたオリジナル問題にする。
- 出題傾向のデータは `<script>` 内の配列 `F`（分野×年度）と `T`（年度別テーマ）。新年度の追加はここに1行足す。
- 学習計画の時期（`#phases` の data-s/data-e は YYYY-MM-DD）とカウントダウン日付（共テ2028/1/15・前期2028/2/25は例年からの推定）は対象学年に合わせる。年度替わりで新高2向けにするなら全部1年ずらす。
- 試験日・配点などの入試情報は年度ごとに変わるので、更新時は神戸大学受験生ナビ・募集要項で確認する。
- スマホ（幅390px前後）で横スクロールが出ないことを確認する。
