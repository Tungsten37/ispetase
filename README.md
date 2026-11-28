# IsPETase の類似配列検索

PETを分解する酵素 IsPETase（UniProt: [A0A0K8P6T7](https://www.uniprot.org/uniprotkb/A0A0K8P6T7)）を起点に、UniProt のデータ取得、BLAST による類似配列検索、Python による集計までを一通り行った記録です。

## IsPETase について（UniProt のエントリから）

| 項目 | 内容 |
| --- | --- |
| 名前 | Poly(ethylene terephthalate) hydrolase（別名: PET hydrolase, PETase） |
| 由来 | *Pseudideonella sakaiensis*（旧名 *Ideonella sakaiensis*）、細菌 |
| 働き | PET を MHET（mono(2-hydroxyethyl) terephthalate）に加水分解する |
| EC 番号 | 3.1.1.101（加水分解酵素 > エステル結合 > カルボン酸エステル） |
| ファミリー | AB hydrolase superfamily（α/β-hydrolase fold） |
| 長さ | 290 残基（N 末端にシグナルペプチドあり） |

## 環境

```bash
conda create -n ispetase -c conda-forge python=3.12 biopython pandas matplotlib jupyterlab
conda activate ispetase
```

## ファイル構成

```
ispetase/
├── data/
│   ├── A0A0K8P6T7.fasta       # IsPETase の配列（UniProt）
│   └── blast_results.tsv      # BLAST の結果（UniProt のウェブ版）
├── scripts/
│   ├── composition.py         # 配列の長さとアミノ酸組成
│   └── blast_summary.py       # BLAST の結果の集計
├── identity_hist.png          # 同一性の分布
└── README.md
```

スクリプトはプロジェクトの一番上のフォルダで実行します（例: `python scripts/composition.py`）。

## 手順

1. UniProt から IsPETase の FASTA を取得する。

   ```bash
   curl -o data/A0A0K8P6T7.fasta https://rest.uniprot.org/uniprotkb/A0A0K8P6T7.fasta
   ```

2. Biopython（`SeqIO.read`）で FASTA を読み、長さとアミノ酸組成を数える。
3. UniProt のウェブ版 BLAST で類似配列を検索し、結果を TSV でダウンロードする（2026年11月28日）。

   | 設定 | 値 |
   | --- | --- |
   | プログラム | blastp |
   | データベース | UniProtKB（Swiss-Prot + TrEMBL） |
   | 置換行列 | BLOSUM62 |
   | 最大ヒット数 | 250 |
   | E 値のしきい値 | 10 |
   | その他 | すべて既定値 |

4. pandas で BLAST の結果を読み、データベースの内訳、各指標の分布、生物種を集計する。

## 結果

### 配列

- 長さは 290 残基で、UniProt の記載と一致した。
- 多いアミノ酸の上位は ＿＿（＿%）、＿＿（＿%）、＿＿（＿%）。

### BLAST

- **ヒットの内訳**: 250 件のうち TrEMBL（自動登録）が 247 件、Swiss-Prot（人が確認）が 3 件で、うち 1 件は IsPETase 自身。
- **E 値**: 最大でも 1.4e-81 で、すべて偶然とは考えにくい一致だった。しきい値（10）は結果に影響していない。
- **分布**: Score、Identities、Positives のどれも、大半が下位に固まり、少数だけが飛び抜けて高い形だった。飛び抜けて高いヒットは、3 つの指標すべてで Hit の上位 10 件に入っている。

  | 指標 | 最小 | 中央値 | 最大 |
  | --- | --- | --- | --- |
  | Score（bits） | 655 | 668 | 1498 |
  | Identities（%） | 45.6 | 50.2 | 100.0 |
  | Positives（%） | 62.5 | 66.1 | 100.0 |

  ![同一性の分布](identity_hist.png)

- **近い仲間**: 2 位と 3 位は *Rhizobacter gummiphilus* のタンパク質で、同一性は 97.2% と 95.5%。この種は 250 件中 9 件と最も多い。4 位は *Acidovorax delafieldii* の PBS(A) depolymerase（別のポリエステルを分解する酵素）で、同一性は 78.6%。
- **生物種**: 250 件に 207 種が含まれ、さまざまな細菌に仲間がいる。
- **名前**: 自動で付いた名前は Dienelactone hydrolase、Triacylglycerol lipase、Alpha/beta hydrolase などばらばらで、名前だけでは働きを判断できない。

### 長さの違うヒットの確認

9 位のヒット（A0ABQ4Q7Y9、*Noviherbaspirillum aridicola*、TrEMBL、451 残基）は、長さが IsPETase（290 残基）と大きく違うため確認した。

- IsPETase の 29〜285 番（シグナルペプチドを除く本体のほぼ全体）が、相手の 181〜441 番と並んでいた。
- 自動注釈では、N 末端にシグナルペプチド、44〜174 番に Galactose-binding domain-like 構造（Gene3D）、180〜450 番に PET hydrolase/cutinase-like ドメインが予測されている。
- PETase 様の触媒ドメインに、基質に結合するモジュールが付いたタンパク質の可能性がある（予測のみで、実験的な裏付けはない）。

## 限界と次にやること

- BLAST は上位 250 件で打ち切られている。250 位でも同一性が 45% あるため、より遠い仲間は含まれていない。
- ヒットのほとんどが TrEMBL で、働きは実験で確かめられていない。
- 次は、ヒット数の上限を上げることと、HMMER（プロファイル検索）を使うことで遠い仲間まで集め、本数・生物種・長さ・ドメイン構成を集計する。
