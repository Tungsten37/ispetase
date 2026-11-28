# IsPETase の類似配列検索

PETを分解する酵素 IsPETase（UniProt: [A0A0K8P6T7](https://www.uniprot.org/uniprotkb/A0A0K8P6T7)）を起点に、UniProt のデータ取得、BLAST による類似配列検索、Python による集計までを一通り行った。

## IsPETase について（UniProt のエントリから）

| 項目 | 内容 |
| --- | --- |
| 名前 | Poly(ethylene terephthalate) hydrolase（別名: PET hydrolase, PETase） |
| 由来 | *Pseudideonella sakaiensis*（旧名 *Ideonella sakaiensis*）、細菌 |
| 働き | PET を MHET（mono(2-hydroxyethyl) terephthalate）に加水分解する |
| EC 番号 | 3.1.1.101（加水分解酵素 > エステル結合 > カルボン酸エステル） |
| ファミリー | AB hydrolase superfamily（α/β-hydrolase fold）、αヘリックスとβシートからなる特徴的な立体構造を持つ |
| 長さ | 290 残基（N 末端にシグナルペプチドあり） |

## 環境

```bash
conda env create -f environment.yml
conda activate ispetase
```
主なライブラリ: Biopython、pandas、matplotlib

## ファイル構成

```
ispetase/
├── README.md
├── environment.yml
├── analysis
│   ├── E()_hist.png　# BLASTで得たタンパク質群のE値の分布（下3つも同様）
│   ├── Identities(%)_hist.png
│   ├── Positives(%)_hist.png
│   ├── Score(Bits)_hist.png
│   ├── analysis_result.txt # BLASTの集計結果
│   ├── blast_analysis.py # BLASTの結果の集計
│   └── composition.py　# 配列の長さとアミノ酸組成
└── data
    ├── A0A0K8P6T7.fasta　# IsPETaseの配列(UniProt)
    └── blast_results.tsv # BLAST の結果（UniProt のウェブ版を使用）
```

スクリプトはプロジェクトの一番上のフォルダで実行する。

## 手順

1. UniProt から IsPETase の FASTA をダウンロードする。

2. Biopython（`SeqIO.read`）で FASTA を読み、長さとアミノ酸組成を数える(FASTAを読む練習)。

3. UniProt のウェブ版 BLAST で類似配列を検索し、結果を TSV でダウンロードする（2026年11月28日実行）。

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

分析結果はanalysis_result.txtを参照。
- **ヒットの内訳**: 250 件のうち TrEMBLが 247 件、Swiss-Protが 3 件で、うち 1 件は IsPETase 自身。
- **E 値**: 最大でも 1.4e-81 で、すべて偶然とは考えにくい一致だった。しきい値（10）は結果に影響していない。
- **分布**: Score、Identities、Positives のどれも、大半が下位に固まり、少数だけが飛び抜けて高い形だった。飛び抜けて高いヒットは、3 つの指標すべてで Hit の上位 10 件に入っている。

- **相同性の高いタンパク質**: 2 位と 3 位は *Rhizobacter gummiphilus* のタンパク質で、同一性は 97.2% と 95.5%だった。この種は 250 件中 9 件を占め最も多い。4 位は *Acidovorax delafieldii* の PBS(A) depolymerase（別のポリエステルを分解する酵素）で、同一性は 78.6%。
- **生物種**: 250 件に 207 種が含まれ、さまざまな細菌が配列の近いタンパク質をもつ。

### 長さの違うヒットの確認

9 位のヒット（A0ABQ4Q7Y9、*Noviherbaspirillum aridicola*、TrEMBL、451 残基）は、長さが IsPETase（290 残基）と大きく違うため確認した。

- IsPETase の 29〜285 番（シグナルペプチドを除く本体のほぼ全体）が、相手の 181〜441 番と並んでいた。
- 自動注釈では、N 末端にシグナルペプチド、44〜174 番に Galactose-binding domain-like 構造（Gene3D）、180〜450 番に PET hydrolase/cutinase-like ドメインが予測されている。
- PETase 様の触媒ドメインに、基質に結合するモジュールが付いたタンパク質の可能性がある。

## 展望

- BLAST は上位 250 件で打ち切られている。250 位でも同一性が 45% あるため、より遠い分子は含まれていない。
- ヒットのほとんどが TrEMBL で、働きは実験で確かめられていない。
- 次は、ヒット数の上限を上げることと、HMMER（プロファイル検索）を使うことで遠い仲間まで集め、本数・生物種・長さ・ドメイン構成を集計する。
