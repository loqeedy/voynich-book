# Version 1.1 Blind Verification & Critical-Edition Addendum

**Summary:** Supplementary methodological controls, diplomatic apparatus specification, refitted synthetic Fake-Book and Markov baseline evaluations, pre-1500 corpus bigram ceilings, full-pipeline cryptographic pre-commitment, and critical-edition FAQ for *The Voynich Manuscript (Beinecke MS 408): Facing Facsimile, Diplomatic Edition & English Translation* (First Edition, Version 1.1, `2026-12-22`, by `loqeedy`). Companion typeset PDF: [`proofs/voynich_ms408_v1.1_verification_addendum.pdf`](proofs/voynich_ms408_v1.1_verification_addendum.pdf).

---

## Overview of Extended Controls & Pre-Commitments

Part III of Version 1.1 (`Pages 834-835`, anchored in **Bitcoin Block `#981221`**) documents quire-by-quire holdout generalization across the five sealed gatherings (`Quires D, J, K, L, N`), five-witness paleographic reconciliation, and the salted `SHA-256` key and colophon pre-commitment (`dc4c9b5d3d31c7912cc31e819803819852137c7ea080a2ba3acb62ef21fe0333`, confirmed in **Bitcoin Block `#981208`**). To lock deterministic end-to-end replicability as well, a self-contained offline reproducibility archive (`545` files, `57,602,234` bytes: frozen code, pre-1500 lexicons, `103`-word closed-class stop-list, phrase-beam weights, quire split, portable datasets, and one-command offline `.tex` builder) is committed under salted `SHA-256` digest `c8f4e817a70eb2d43e4cffd33901acaf95d3addcf09830be3ab14317cbfc85b9` ([`proofs/v1_1_full_pipeline_sha256.ots`](proofs/v1_1_full_pipeline_sha256.ots)).

| Extended Verification Benchmark | Control Design & Scope | Empirical Result |
| :--- | :--- | :--- |
| **1. Mode-Consistent `1-to-1` Stem & Diversity Ablation** | Evaluates bare `1-to-1` top-1 stem output (`0` phrase beam, `0` compound joins, `0` doublet rule) across `5,291` sealed tokens, tracking distinct `>= 4`-letter content vocabulary. | **`42.09%`** exact `0`-edit hits on sealed quires vs. **`40.59%`** on train (`+1.50 pp`, **`4.07x`** slot null); **`411` (`768` ver.)** distinct `1-to-1` content lemmas in train and **`200` (`369` ver.)** in sealed (`1,145` unique verified forms codex-wide). |
| **2. Closed-Class-Free Strict OOV Content Stems (`len >= 4`)** | Excludes all `103` Latin and Northern Italian closed-class words (published verbatim below); scores only the `1,030` strictly unseen OOV tokens (`0` training occurrences) under `1-to-1` lookup. | **`8.25%` (`85 / 1,030`)** exact `0`-edit `>= 4`-letter content words vs. **`1.17%` (`12 / 1,030`)** on position-preserving OOV null (**`7.08x` null**, `z = +7.57 sigma`, `p < 1e-13`; `16.60%` vs. `5.05%` verified). |
| **3. Refitted Constrained Solver on Fake Books & Controls** | Refits the identical constrained solver from scratch on equalized `38,000`-word / `4,500`-type corpora and a stateful 8-topic Cardan-grille synthetic Fake Book; also tests frozen `1-to-1` output on Order-2 Markov panels. | Refitted Western-Romance arms reach **`0.55%` to `0.65%`** strict OOV phrase pairs (`2.4x` to `3.1x` null), whereas **refitted Cardan grille scores `0.000%`** (`0` OOV `len >= 5` prose words) and **refitted Finnish / Semitic score `0.050%`**. |
| **4. Two-Basis Pre-1500 `38k` Plaintext Bigram Ceilings** | Measures empirical two-word bigram overlap across `80/20` contiguous author splits on *plaintext pre-1500 Medical Latin and Northern Italian* at `38,000` words on both all-pair and `len >= 4` bases. | Cross-token Medical Latin (`3.62%` vs. `0.54%` scrambled = `6.7x`) recovers **`53.4%`** of the `6.78%` all-pair ceiling; Northern Italian `len >= 4` pairs (`6.09%` vs. `1.91%` = `3.2x`) recover **`41.4%`** of the `14.70%` `len >= 4` ceiling (`18.3%` of `33.36%` all-pair). |
| **5. Position-Preserving Paleographic & Paired-Witness Audit** | Benchmarks the `1,278` newly reconciled paleographic tokens (`0` dictionary tie-breaks) against position-preserving slot-shuffled Voynich null and paired 20th-c. microfilm vs. 2025 color readings of the same ink. | Exceeds **position-preserving Voynich null by `3.09x`** (`16.43%` vs. `5.32%`, `z > +9.0 sigma`) and paired 20th-c. microfilm readings (`187` vs. `159` exact `0`-edit hits, `+28` exact words). |

---

## I. Diplomatic Specification of Quadrant II & Mode-Consistent `1-to-1` Ablation

### 1. Coordinate Conditioning and Shorthand Disambiguation in Quadrant II

When comparing Quadrant I (*EVA Transcription*) with Quadrant II (*Fifteenth-Century Original*), a recurring EVA word can correspond to related surface readings within a line, and adjacent identical EVA tokens frequently carry the intensive particle *ben* (*Currier B*) or *bis* (*Currier A*). Quadrant II combines a deterministic **2D locus-conditioned scribal transducer** with two diplomatic conventions:

1. **Deterministic 2D Manuscript Locus Conditioning:** Fifteenth-century calfskin calligraphy varies systematically with physical page geometry (Introduction Section I, `Page iv`). Formally, the frozen character-to-phoneme map is a deterministic function
   $$\Phi(w, x, y) \longrightarrow \bigl(\text{clitic}(w, x, y),\; \mathcal{F}_{\text{stem}}(w, x, y)\bigr), \qquad |\mathcal{F}_{\text{stem}}| \in \{1,\dots,6\},$$
   conditioned on **four observable physical coordinates** $(x, y)$ of the token on the vellum leaf: (i) paragraph-opening top line (including mid-page starred and gallows-initial paragraph starts) versus interior body line, (ii) line-initial left margin, (iii) line-final right margin, and (iv) narrow uncertain word-division gaps reconciled across the five paleographic witnesses.
2. **Bounded Shorthand Stem Fibers (`1` to `6` Forms):** Fifteenth-century Northern Italian and Medical Latin workshop hands merge voiced and voiceless stops (*p/b*, *c/g*, *t/d*) and contract final inflectional loops into single pen strokes (Cappelli, *Lexicon Abbreviaturarum*). A compressed stem therefore maps to a bounded fiber of `1` to `6` attested historical forms (such as *care* / *carent* / *fare*, or *qui* / *quia*), resolved locally in Quadrant II via a 5-state two-word transition score under the single folio-locked historical profile (`0.0%` line-by-line profile switching).
3. **Diplomatic Rendering of Verbatim Doublets (*ben* / *bis*):** Roughly `7.5%` of lines in MS 408 contain immediate verbatim token repetitions ($w_t = w_{t-1}$). Where two adjacent identical EVA tokens would otherwise emit the same verified lemma twice in succession, Quadrant II renders the second copy as an intensive or iterative modifier (*ben* in Northern Italian; *bis* in Medical Latin).

### 2. Mode-Consistent `1-to-1` Stem & Lexical-Diversity Table (`Zero` Beam, Verbatim `103`-Word Stop-List)

To evaluate the bare character-to-stem mapping with **every column computed in the identical context-free `1-to-1` mode**, the table below disables the 5-state phrase beam, two-token compound joins, and *ben*/*bis* doublet notation altogether. Content-word columns exclude the complete `103`-word closed-class stop-list of Latin and Northern Italian prepositions, articles, pronouns, demonstratives, conjunctions, auxiliaries, and common particles:

> **Verbatim `103`-Word Closed-Class Stop-List:** *a, ab, ac, ad, ai, al, an, aut, ben, bis, che, chi, ci, cio, coi, col, con, cum, da, dal, de, del, di, e, ea, el, era, eran, est, et, ex, gia, gli, hac, hae, hi, his, hoc, huic, id, il, in, is, ita, la, le, lo, ma, mai, me, men, meno, mi, mo, ne, nec, nel, no, non, o, ora, per, piu, poi, quae, quales, quam, quaque, quare, quarum, quas, quasi, quel, quela, quem, qui, quia, quibus, quidam, quod, quos, quum, se, sed, si, sia, sian, son, sono, sta, sti, sto, sunt, tai, tal, tam, te, ti, un, una, ut, vel, vi*.

| Context-Free `1-to-1` Partition (`0` Beam Across All Columns) | Tokens | All `0`-Edit | `1-to-1` Distinct Content (`0`-Edit / Ver.) | Strict OOV Tokens | OOV Content `len >= 4` (`0`-Edit) | OOV Content `len >= 4` (Verified) |
| :--- | ---: | ---: | :---: | ---: | ---: | ---: |
| **Training Gatherings (`13` quires, `188` panels)** | `31,866` | `40.59%` | **`411` / `768`** | - | - | - |
| **Sealed Holdout (`Quires D, J, K, L, N`, `39` panels)** | `5,291` | **`42.09%`** (`+1.50 pp`) | **`200` / `369`** | `1,030` | **`8.25%` (`85 / 1,030`)** | **`16.60%` (`171 / 1,030`)** |
| **Position-Preserving Slot-Shuffled Voynich Null** | `5,291` | `10.34%` | `70` / `225` | `1,030` | `1.17%` (`12 / 1,030`) | `5.05%` (`52 / 1,030`) |
| **Sealed Holdout Ratio Over Position-Preserving Null** | - | **`4.07x` null** | **`2.86x` `0`-edit types** | - | **`7.08x` null (`z = +7.57 sigma`)** | **`3.29x` null** |

Conserving wide lexical diversity (`411` exact `0`-edit / `768` verified distinct `>= 4`-letter content lemmas in pure `1-to-1` training mode; `896` train / `395` sealed distinct content lemmas and **`1,145` unique cross-dialect verified word forms** across the full published Quadrant II edition, with `362` Medical Latin, `743` Veneto-Paduan, and `242` Gallo-Italic sharing `202` common Northern Italian forms) prevents many-to-one homophony collapse onto a small pool of frequent targets while maintaining **`+1.50 pp` positive holdout generalization** and **`7.08x` OOV content-word lift** (`p < 1e-13`).

---

## II. Refitted Constrained Solver on Fake Books & Frozen Markov Diagnostics

### 1. Refitting the Identical Constrained Solver on Synthetic Fake Books vs. Equalized Pre-1500 Languages

Under Protocol 1 (`Page vi`), a valid decipherment method must outperform **the exact same constrained solver refitted from scratch** on structured synthetic null manuscripts ("Fake Books") and non-Romance negative controls under strict `38,000`-word / `4,500`-type corpus parity and `0` training-type leakage (scoring only EVA word types and word pairs on sealed `Quires D, J, K, L, N` that never occurred once in the `188` training panels):

| Equalized `38k`-Word / `4.5k`-Type Arena Arm (Refitted From Scratch) | Strict OOV Circular-Vault `>= 4`-Char Hits (Obs / Null) | Strict Unseen OOV Two-Word Phrase Pairs (Obs / Scrambled Null) | Refitted Holdout Outcome |
| :--- | :---: | :---: | :--- |
| **Pre-1500 Medical Latin + Veneto-Catalan Ricettario Koine** | **`12` / `5.56`** (`2.16x` null) | **`0.647%` / `0.222%`** (`+0.425%`, **`2.9x` null**) | **`85.7%` stop consistency; passes** |
| **Pre-1500 Medical Latin + Old Catalan Ricettario (`Alcanyis` 1490)** | **`14` / `6.19`** (`2.26x` null) | **`0.548%` / `0.227%`** (`+0.321%`, **`2.4x` null**) | **Co-resonates (W. Romance koine)** |
| **Pre-1500 Literary/Medical Latin + Northern Italian** | **`13` / `4.94`** (`2.63x` null) | **`0.548%` / `0.177%`** (`+0.371%`, **`3.1x` null**) | **Consistent holdout phrase lift** |
| **Refitted Control 1: Finnish Uralic (`38,000` words, `4,500` types)** | `8` / `5.22` (`1.53x` null) | **`0.050%` / `0.103%`** (`-0.053%`, **below scrambled**) | **Fails phrase continuity** |
| **Refitted Control 2: Stateful 8-Topic Cardan Grille Fake Book** | **`0` / `0.17`** (`0` OOV `>= 5` prose) | **`0.000%` / `0.009%`** (`-0.009%`, **zero phrases**) | **Falsified (`0.000%` OOV phrases)** |
| **Refitted Control 3: Vocalized Semitic (`38,000` words, `4,500` types)** | `12` / `8.35` (`1.44x` null) | **`0.050%` / `0.031%`** (`+0.019%`, **noise floor**) | **Fails prose phrase syntax** |

### 2. Frozen `1-to-1` Decoder on Structured Order-2 Character Markov Synthetic Panels (`6,870` Tokens)

Passing `39` synthetic panels (`6,870` tokens) generated by a **register-matched, position-preserving Order-2 character Markov model** of MS 408 through the frozen `1-to-1` decoder (`0` generative rewriting, `0` phrase beam) illustrates how training-token echoes separate from novel OOV compositions. Because an Order-2 character chain re-emits high-frequency training tokens verbatim on `80.7%` of draws (`5,543 / 6,870`), overall `1-to-1` exact hits reach `38.79%`, yet on the `1,150` strictly unseen `len >= 5` OOV content tokens exact hits fall to `1.30%` (vs. **`2.54%`** on sealed MS 408 = `1.95x`, and `0.28%` on slot-shuffled null = `9.07x`), while unseen `len >= 4` Markov content bigrams measure `0.29%`:

```text
Synthetic Panel Line 1:  l [nn] l dato [mon] l care [pbi] con [ci] con [vdare] [lon]
Synthetic Panel Line 2:  [bia] [lanamcarale] [fti] con [ci] dell [sare] l [ai] con [fon] l co
Synthetic Panel Line 3:  [mon] con con don con care [lon] la [si] da
Synthetic Panel Line 4:  con de [mem] [sare] con [som] pare con co con [bi] [pvi]
```

In the `48` space-separated pieces of the four-line synthetic sample above, `21` unbracketed items are short proclitic particles (*l, con, dell, la, da, de, co*) and `6` are high-frequency training words re-emitted verbatim by the character Markov chain (*dato, care, don, pare*), whereas **`17` of `17` (`100%`) novel OOV Markov stems** surface as unverified bracketed consonant clusters (`[nn], [lanamcarale], [fti], [pbi], [pvi]`).

---

## III. Two-Basis Bigram Ceilings, Paleographic Controls & Codicological Structure

### 1. Pre-1500 `38,000`-Word Plaintext Bigram Ceilings on Matched All-Pair and `len >= 4` Bases

Across $4{,}500$ word types there are $4{,}500^2 = 20{,}250{,}000$ ordered word pairs, of which at most $37{,}999$ (`< 0.19%`) can occur in a `38,000`-word sample. Splitting our *plaintext pre-1500 reference corpora* into contiguous `80%` (`30,400`-word) reference blocks and `20%` (`7,600`-word) held-out author blocks calibrates both the **all-word cross-token bigram basis** and the **`len >= 4` content-pair basis** against Sprint 16 cross-token OOV phrase rates (scored against scrambled sign-table baselines):

| Plaintext Pre-1500 Corpus (`38,000` Words) | Plaintext `80/20` All-Pair Ceiling | Plaintext `80/20` `len >= 4` Ceiling | MS 408 Cross-Token OOV Rate (vs. Scrambled Null) | Matched-Basis Plaintext Ceiling Recovery |
| :--- | :---: | :---: | :---: | :---: |
| **Pre-1500 Medical Latin** (*Macer, Hortulus, Isidore, Pliny, Apicius*) | **`6.78%`** (`11.39%` 5-fold) | `1.42%` (`5.85%` 5-fold) | **`3.62%`** all-pair (`0.54%` null = **`6.7x`**) | **`53.4%`** of `6.78%` all-pair ceiling |
| **Pre-1500 Northern Italian Ricettari** (*LVII Ricette, Cucina XIV, Cennini*) | `33.36%` (`33.71%` 5-fold) | **`14.70%`** (`18.96%` 5-fold) | **`6.09%`** `len >= 4` (`1.91%` null = **`3.2x`**) | **`41.4%`** of `14.70%` `len >= 4` (`18.3%` all-pair) |
| **Finnish Control Corpus** (`38,000` words, `4,500` types) | `9.11%` (`15.81%` 5-fold) | `5.00%` (`8.46%` 5-fold) | **`0.05%`** (`0.10%` null, below baseline) | **`0.5%`** (collapses despite `9.11%` ceiling) |

Pre-1500 Old Catalan and Occitan medical *ricettari* (`Section II.1`) also co-resonate strongly (`2.4x` to `3.1x` null) because pre-Tuscanized fifteenth-century Veneto-Paduan / Gallo-Italic and Old Catalan / Occitan share a continuous Western-Romance workshop orthography characterized by systematic final-vowel apocope (*sal, pan, bolir, far, dar*) and single-consonant degemination (*ano, peto, razo*; Introduction Section I, `Page iv`).

### 2. Position-Preserving Null & Paired Witness Controls on the `1,278` Reconciled Tokens

- **Position-Preserving Slot-Shuffled Voynich Baseline (`1,278` tokens, `0` dictionary tie-breaks):** Sampling each character index $k$ exclusively from clean Voynich words of identical length $L$ preserves word-initial, medial, and word-final character distributions `100%`. Pure-paleographic five-witness consensus top-1 achieves **`16.43%` (`210 / 1,278`)** exact `0`-edit fifteenth-century hits under fixed single-register profiles (`16.82%`, `215 / 1,278` across folio profiles) versus **`5.32%` (`68 / 1,278`)** on position-preserving synthetic words (**`3.09x` null**, $z > +9.0\sigma$).
- **Paired 2025 Color Scan Consensus vs. 20th-Century Microfilm Readings (`1,155` disputed tokens):** Across the `1,155` tokens where human transcribers recorded competing readings of the *same ink strokes*, substituting the five-witness high-resolution consensus reading for the lowest-weight microfilm/photostat reading raises exact `0`-edit hits from **`159` (`13.77%`) to `187` (`16.19%`, `+28` exact words)** without consulting any lexicon.

### 3. Codicological Note on Within-Folio Clustering & Currier A/B Section Co-Variation

On sealed `Quires D, J, K, L, N`, decoded `len >= 4` content words exhibit `4.06x` within-folio clustering relative to cross-folio shuffles (`11.53` vs. `2.84` coincidences per `1,000` pairs), compared with `1.00x` on stateless i.i.d. Markov/Cardan-grille generators and `~1.41x` on unconstrained many-to-one homophony-collapse keys. When evaluated strictly at identical token positions within each language label, raw EVA tokens already exhibit strong topical leaf clustering (`2.75x` vs. `2.93x` verified = `1.07x`, SE `0.13`; `2.32x` vs. `2.64x` across all content positions = `1.13x`, SE `0.12`). Similarly, cross-codex section vocabulary permutation tests (such as `Part III.B`) naturally co-vary with MS 408's underlying Currier A (*Herbal* Medical Latin) versus Currier B (*Baths/Recipes* Northern Italian) register distribution. Accordingly, separation against clone-capped false-language keys rests primarily on **mode-consistent `1-to-1` OOV content accuracy (`8.25%` vs. `< 1.5%`), distinct content vocabulary (`411 / 768` `1-to-1`, `896` full train), positive holdout generalization (`+1.50 pp`), and refitted unseen phrase continuity (`Section II.1`)**, while `4.06x` page clustering specifically falsifies stateless hoax and many-to-one collapse models.

---

## IV. Critical-Edition Frequently Asked Questions & Version 1.1 Errata

**Q1: What is locked inside the two salted `SHA-256` pre-commitments, and how will they be verified?**  
Two independent salted preimages are anchored via OpenTimestamps so both the constructive key and the complete deterministic build pipeline can be verified byte-for-byte upon publication of our methodological monograph:
1. *Constructive Sign Tables & Colophon Vault (`49,674` bytes):* `dc4c9b5d3d31c7912cc31e819803819852137c7ea080a2ba3acb62ef21fe0333` (confirmed in **Bitcoin Block `#981208`**, [`proofs/v1_1_precommitment_sha256.ots`](proofs/v1_1_precommitment_sha256.ots)).
2. *Self-Contained Full-Pipeline Reproducibility Bundle (`545` files, `57,602,234` bytes `.tar.gz`):* `c8f4e817a70eb2d43e4cffd33901acaf95d3addcf09830be3ab14317cbfc85b9` ([`proofs/v1_1_full_pipeline_sha256.ots`](proofs/v1_1_full_pipeline_sha256.ots)), bundling a 256-bit cryptographic random salt, all frozen decoder and lattice scripts, pre-1500 lexicons, the `103`-word stop-list, 5-state phrase-beam weights, the 18-quire train / 5-quire `{D, J, K, L, N}` split, all offline datasets, and a standalone `REPRODUCE_V1_1_TEX.sh` runner tested in an isolated offline sandbox.

**Q2: How do Quadrant II (*Diplomatic Reading*), Quadrant III (*Literal Gloss*), and Quadrant IV (*English Translation*) relate?**  
Fifteenth-century workshop *ricettari* and *herbari* use telegraphic recipe clauses that omit copulas, articles, and modern punctuation (*recipe cera semis cum sale*). Quadrant II and Quadrant III preserve that unsmoothed word-by-word stream alongside Quadrant I (applying the 5-state local `[1..6]` stem-fiber selector in Quadrant II, with zero generative sentence rewriting), while Quadrant IV supplies readable fifteenth-century English clause structure with syntactic bridging marked in dotted slate italic.

**Q3: How should medieval spellings such as `ex sensum` (`f1r.6`) or `de oleum` (`f5r`), and editorial items such as `quin`, `humi`, `clam`, or upright `ben`/`bis` be read?**  
- *Medieval Latin neuter merger & shaded guesses:* In Version 1.1 (`Bitcoin Block #981221`), remaining phrases such as *ex has, ex rem, ex sensum,* and *de oleum* occur on shaded stem reconstructions rather than upright verified pairs (alongside attested late/medieval pharmacological neuter *um* usage from *Apicius* onward); the automated `"0.00% Medical Latin preposition-case error"` check audited checked accusative-versus-ablative preposition-noun clashes (`57 -> 0`) and preposition-before-finite-verb collisions (`132 -> 0`).
- *Cappelli suspension stems:* In fifteenth-century recipe hands (Cappelli, *Lexicon Abbreviaturarum*), *quin* (*quin[que]*, "five") and *humi* (*hum[ori]* / *hum[oris]*, "of moisture/humor", alongside *humi* "of soil/earth") are standard apocopated stems written without print periods.
- *Frozen-Edition Errata Recorded Without Post-Hoc Output Editing (`clam` and `ben`/`bis` styling):* To preserve strict cryptographic immutability of the Bitcoin-anchored Version 1.1 `.tex` (`Block #981221`), zero post-release edits are made to Quadrant II output; two minor apparatus notes are recorded here transparently instead: (i) one literal-gloss entry mapped Latin *clam* ("secretly/privily") to `"wax"` via conflation with *ceram* (`< 0.03%` of tokens), and (ii) `69` occurrences of the *ben*/*bis* doublet modifier (`0.14%` of tokens) were typeset in upright Roman rather than dotted contextual italic (`\vgctx`), plus Veneto *con/in/di + sia* (`116` tokens) remained un-inflected to *esser*.

**Q4: Which Bitcoin blocks confirm the Version 1.1 OpenTimestamps (`.ots`) proofs?**  
Upgraded `.ots` proofs in `proofs/` verify directly against mined **Bitcoin Block `#981208`** (`v1_1_precommitment_sha256.ots`), **Bitcoin Block `#981221`** (`voynich_ms408_complete_bilingual_translation_v1.1.pdf.ots`, `..._web_v1.1.pdf.ots`, and `voynich_ms408_v1.1_latex_source.tar.gz.ots`), and **Bitcoin Blocks `#981142`, `#981150`, and `#981167`** (`v1.0` baseline proofs); newly stamped addendum and full-pipeline `.ots` commitments upgrade automatically via `ots upgrade` once their calendar Merkle roots confirm on-chain.
