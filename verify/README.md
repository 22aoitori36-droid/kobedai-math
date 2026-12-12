# 演習問題の検証スクリプト

`index.html` の演習問題（307題）の答えを Python で検証するスクリプトです。問題を追加・修正したら、該当するスクリプトに assert を足して実行してください。

| ファイル | 対象 |
|---|---|
| `calc.py` | 微分・方程式（p1, dif-01〜13）、積分（itg-01〜06） |
| `int.py` | 整数・論証（p2, int-01〜18） |
| `prob.py` | 確率・場合の数（p3, p7, prb-01〜17） |
| `seq.py` | 数列（p5, seq-01〜13）、式と証明・複素数（alg-01〜03）、指数・対数（exp-01〜04） |
| `geo.py` | 図形と方程式（p4, fig-01〜11）、三角比・ベクトル（p6, vec-01〜09）、2次関数（qdr-01〜06） |
| `calc2.py` `int2.py` `prob2.py` `seq2.py` `geo2.py` | 第2弾（dif-14〜, itg-07〜, int-19〜, prb-18〜, seq-14〜, alg-04〜, exp-05〜, fig-12〜, vec-10〜, qdr-07〜） |
| `calc3.py` `int3.py` `prob3.py` `seq3.py` `geo3.py` | 第3弾（dif-28〜, itg-15〜, int-35〜, prb-34〜, seq-26〜, alg-08〜, exp-09〜, fig-22〜, vec-20〜, qdr-13〜） |
| `lint.py` | index.html の書式チェック（属性・数式の区切り・`<` `&` のエスケープ・id の重複） |

実行（sympy が必要：`pip install sympy`）:

```
python verify/calc.py
python verify/lint.py
```

## review/（独立再検証、2026-12-12）

全307題を、作成時とは別に問題文だけから解き直して【答】と照合したスクリプト。
checkA 微分・方程式／checkB 積分・2次関数・式と証明／checkC 整数・論証／checkD 確率・場合の数／checkE 数列・指数対数／checkF 図形と方程式（numpy が必要）／checkG 三角比・ベクトル。

```
python verify/review/checkA.py
```
