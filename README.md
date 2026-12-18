# How many edges must a hypergraph switch replace?

[日本語](#日本語) · [Research note, 5 pages](main.pdf) · [LaTeX source](main.tex) · [Certificates](certificates.json) · [Verification](#verification)

**Eleven vertices suffice to rule out all switches of size at most three.** The degree vector below has exactly two simple 3-uniform realizations. Each contains 91 triples. They share 87, so the only way to move between them is to replace four triples at once.

For every fixed $r\ge 3$, the worst-case switch size on $n$ vertices grows as **$\Theta_r(n^r)$**. The lower bound holds even with only two realizations, both in the unrestricted model and in the model with one vertex from each of $r$ prescribed parts. The [note, Sections 3–4](main.pdf#page=3) gives an explicit construction and a proof.

## The question

The vertices are labeled. Each edge is a set of $r$ distinct vertices, and an edge may occur at most once. A switch of size $t$ replaces $t$ edges by $t$ new ones, preserving the degree of every vertex. Every intermediate state must satisfy the same conditions. We allow arbitrary replacements of this kind. In the partite model the allowed edges must also respect the given parts.

The eleven-vertex example answers [Ferrara and Reiniger, REGS Question 1](https://dwest.web.illinois.edu/regs/hypdeg.html) negatively for $r=3$ and contradicts [Behrens, Conjecture 3.4.2, p. 77](https://scispace.com/pdf/graph-centers-hypergraph-degree-sequences-and-induced-215rckkftq.pdf#page=91) ([thesis record](https://digitalcommons.unl.edu/mathstudent/63/)). The latter allows 2-switches and transversal 3-switches. The example also answers the support-bound part of [Deza and Onn, Question 1.5](https://arxiv.org/pdf/2206.07517#page=3). A nonzero balanced binary labeling needs at least eight nonzero entries, exceeding $2r=6$.

## The eleven-vertex certificate

| Vertex | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Degree | 19 | 34 | 21 | 32 | 22 | 14 | 29 | 30 | 40 | 27 | 5 |
| Weight | −9 | 17 | −8 | 10 | −1 | −17 | 8 | 9 | 26 | 1 | −27 |

Let $P$ contain all triples whose three vertex weights sum to a positive number. Of the 165 possible triples, 87 are positive and exactly eight have weight zero. These eight split into two rows.

| | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| A | (0,1,2) | (0,3,4) | (5,6,7) | (8,9,10) |
| B | (0,5,8) | (0,6,9) | (1,3,10) | (2,4,7) |

**Why are there only two realizations?** Both $P\cup A$ and $P\cup B$ have the given degrees. For any realization $H$, the sum of its edge weights is fixed by the degrees.

$$
\sum_{e\in H}\sum_{v\in e}w_v
= \sum_v d_v w_v
= \sum_{e\in P}\sum_{v\in e}w_v.
$$

The last quantity is the maximum over all subsets of triples. Every positive triple is therefore forced and every negative triple is forbidden. After taking $P$, vertex 0 needs two incidences and each other vertex needs one.

Each link below is labeled by a vertex that occurs in exactly the two adjacent zero triples. Exactly one of them must be chosen.

```text
A1 ─1─ B3 ─3─ A2 ─4─ B4 ─7─ A3 ─5─ B1 ─8─ A4 ─9─ B2
```

Alternating choices force the whole of row A or the whole of row B. Both work, and their four triples are disjoint as edge sets. The degrees are pairwise distinct, so the two realizations remain different up to isomorphism. We do not claim that eleven is the smallest possible order.

## What was known

In a binary three-way array, the counts at fixed coordinate values are exactly the vertex degrees of a tripartite 3-uniform hypergraph. A *bad configuration* of weight $t$ in [Fishburn et al. (1991)](https://www.sciencedirect.com/science/article/pii/0012365X9190106C) corresponds to a size-$t$ switch.

[Santoyo and Vallejo (2008)](https://doi.org/10.1016/j.tcs.2008.06.004) report that no fixed bound on these weights suffices to detect nonuniqueness. This already implies that no constant switch size suffices for connectivity. [Fishburn et al. (1997), Theorem 5](https://vanderbei.princeton.edu/tex/myPapers/discreteRadonTransform.pdf#page=9) also yields a linear lower bound by the reduction in [Section 2](main.pdf#page=2).

The quantitative result proved here gives two realizations at distance $10R^r-6$ on $(6r^2+16r-12)(R-1)+2r+6$ vertices for every $R=2^m$, $m\ge1$. For $r=3$ this is $90R-78$ vertices. Adding isolated vertices fills the gaps between successive orders. The upper bound follows by directly replacing the entire difference. The constants implicit in the growth rate depend on $r$.

This is a research draft. The comparison with Santoyo and Vallejo relies on their abstract. A full quantitative comparison remains open, and no priority claim is made. Generative AI assisted with the constructions, proofs, writing and code.

## Verification

Use Python 3.9 or newer with the standard library. From this folder run

```sh
python3 verify.py
python3 verify_family.py
```

| Certificate | Vertices | Forced positive triples | Zero triples | Edges per realization | Realizations | Minimum switch size |
|---|---:|---:|---:|---:|---:|---:|
| `eleven` | 11 | 87 | 8 | 91 | 2 | 4 |
| `prism` | 12 | 106 | 8 | 110 | 2 | 4 |
| `tomography` | 12 | 107 | 10 | 111 | 2 | 4 |

- [verify.py](verify.py) reads [certificates.json](certificates.json), regenerates every triple, checks the weight maximum and enumerates every subset of zero triples. Vertex labels start at 0. The arrays `A` and `B` hold the four triples unique to each realization. Run `python3 verify.py --export > edges.json` to obtain both complete edge lists as `H` and `J`.
- [verify_family.py](verify_family.py) tests the construction for $3\le r\le8$ and $1\le m\le4$ at the group level. For $r=3,m=1$ it also examines all 171,700 triples on 102 vertices. Exactly 148 triples have zero weight, split into two sets of 74. The proof for all parameters is in the PDF.
- To rebuild the PDF, run `tectonic main.tex` with [Tectonic](https://tectonic-typesetting.github.io/). The two Python checks run independently of TeX.

---

## 日本語

### 単純一様ハイパーグラフの連結に必要な同時交換辺数

[英語の研究ノート（PDF・全5ページ）](main.pdf) · [原稿](main.tex) · [反例データ](certificates.json)

**11頂点で、3辺以下の交換を何回繰り返しても移り合えない二つの実現があります。** 各実現は91辺からなり、共通の87辺を除く4辺を一度に交換する必要があります。

頂点にはラベルを付け、各辺は相異なる $r$ 頂点の集合とします。辺の重複は禁止します。各頂点の次数を保ちながら、1手で $t$ 辺を削除して同数の新しい辺を加えるとき、交換サイズを $t$ と呼びます。途中でもこの条件を守ります。固定する量は各頂点の次数で、三部版では三次元0–1配列の一次周辺和に当たります。

この11頂点例は [REGS Question 1](https://dwest.web.illinois.edu/regs/hypdeg.html) の3一様の場合と、[Behrens の博士論文の予想3.4.2](https://scispace.com/pdf/graph-centers-hypergraph-degree-sequences-and-induced-215rckkftq.pdf#page=91) に対する反例です。11頂点が最小かどうかは未確定です。

### 11頂点例の証明

頂点を0から10まで順に並べます。指定次数 $d$、補助重み $w$ と、重みの和が0になる三つ組の全リストは次の通りです。

```text
d = (19, 34, 21, 32, 22, 14, 29, 30, 40, 27, 5)
w = (-9, 17, -8, 10, -1,-17,  8,  9, 26,  1,-27)

A = {(0,1,2), (0,3,4), (5,6,7),  (8,9,10)}
B = {(0,5,8), (0,6,9), (1,3,10), (2,4,7)}
```

165個の三つ組のうち、重みの和が正の87個を $P$ とします。$P\cup A$ と $P\cup B$ の次数はどちらも $d$ です。どの実現でも全辺の重みの合計は $\sum_v d_v w_v$ に固定され、これは正の辺だけをすべて取ったときの最大値に一致します。したがって正の辺は必ず入り、負の辺は一つも入りません。

残る必要次数は頂点0で2、他ではすべて1です。各行の三つ組に左から1〜4の番号を付けます。下の線上の数字は、両端の三つ組だけに現れる頂点です。

```text
A1 ─1─ B3 ─3─ A2 ─4─ B4 ─7─ A3 ─5─ B1 ─8─ A4 ─9─ B2
```

隣同士のちょうど一方を選ぶため、左端の選択で全体が決まります。可能なのは A 全体と B 全体だけで、どちらも残りの条件を満たします。途中に使える第三の実現はなく、最小交換サイズは4です。全次数が異なるため、同型を除いても二つは区別できます。

### 無限族と先行研究

任意の固定した $r\ge3$ で、$n$ 頂点上の必要交換サイズの最悪値は **$\Theta_r(n^r)$** です。通常の単純 $r$ 一様と、指定した $r$ 部から各1点を取る場合のそれぞれで、実現が二つだけの次数列を構成できます。両モデルでは次数列を別々に作ります。

| 3一様の場合の頂点数 | 102 | 282 | 642 | 1,362 |
|---|---:|---:|---:|---:|
| 最小交換サイズ | 74 | 634 | 5,114 | 40,954 |

[本文第3〜4節](main.pdf#page=3)では、最後の表での1辺の選択が、前の段に戻るたびに2倍の本数の違いを強制する仕組みを証明します。

固定本数では足りないことは、離散トモグラフィーの [Santoyo・Vallejo（2008年）](https://doi.org/10.1016/j.tcs.2008.06.004) の結果からも従います。[Fishburn ほか（1997年）の定理5](https://vanderbei.princeton.edu/tex/myPapers/discreteRadonTransform.pdf#page=9)から線形下界を得る変換も本文第2節に記しました。2008年論文は抄録での確認にとどまり、構成の定量的な比較は未完了です。初出の主張はしていません。構成・証明・執筆・検算コードの作成に生成AIを使用した研究草稿です。

### 再現方法

このフォルダで Python 3.9 以上を使います。外部ライブラリは不要です。

```sh
python3 verify.py
python3 verify_family.py
```

1本目は11頂点例と異なる二つの12頂点例について、零重み辺の全ての部分集合を調べます。各例で実現数は2、最小交換サイズは4です。全辺リストは `python3 verify.py --export > edges.json` で保存できます。2本目は無限族の有限検算で、102頂点例では全171,700個の三つ組も調べます。PDFの再生成には `tectonic main.tex` を使います。
