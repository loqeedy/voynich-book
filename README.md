# The Voynich Manuscript (Beinecke MS 408)
### Facing Facsimile, Diplomatic Edition & English Translation (Version 1.1)

**Author:** `loqeedy` · **Edition:** First Edition, Version 1.1 (`2026-12-22`) · **License:** [CC BY-NC-SA 4.0](LICENSE) (text) · [MIT](LICENSE) (scripts) · [SIL OFL 1.1](OFL_FONT_NOTICE.txt) (`VoynichEVA.ttf`)

Complete folio-by-folio diplomatic edition and English translation of all **227 extant panels** (`5,389` lines, circular rings, and diagram labels) of Yale Beinecke MS 408 in Early Fifteenth-Century **Medical Latin** (*Currier A*) and **Northern Italian** (*Veneto-Paduan* and *Gallo-Italic*, *Currier B*).

## Blind Proof of Genuine Decipherment

Constructive sub-word tables and positional encoding rules are withheld pending a separate technical monograph, locked prior to release under two 256-bit salted `SHA-256` pre-commitments: the constructive sign-table & colophon vault (`dc4c9b5d3d31c7912cc31e819803819852137c7ea080a2ba3acb62ef21fe0333`, confirmed on Bitcoin in **Block `#981208`** via [`proofs/v1_1_precommitment_sha256.ots`](proofs/v1_1_precommitment_sha256.ots)) and the self-contained offline full-pipeline reproducibility bundle (`c8f4e817a70eb2d43e4cffd33901acaf95d3addcf09830be3ab14317cbfc85b9`, [`proofs/v1_1_full_pipeline_sha256.ots`](proofs/v1_1_full_pipeline_sha256.ots)). Readers can audit five independent blind falsification checks directly in **Introduction Sections I-III** (`Pages iv-vii`), **Part III** (`Pages 834-835`), and the companion [**Blind Verification & Critical-Edition Addendum (`VERIFICATION_ADDENDUM.md`)**](VERIFICATION_ADDENDUM.md) ([**typeset PDF**](proofs/voynich_ms408_v1.1_verification_addendum.pdf)):

| Blind Falsification Test | Scope & Zero-Wildcard Control | Verified Outcome |
| :--- | :--- | :--- |
| **1. Quire-by-Quire Holdout Parity** | `5` complete physical gatherings (`Quires D, J, K, L, N`; `39` panels, `975` lines & labels) sealed outside key discovery vs. `13` training gatherings (`188` panels, `4,414` lines & labels). | **`58.28%`** verified 15th-c. upright readings on sealed quires vs. **`58.83%`** on training quires (`-0.55 pp` gap; zero holdout drop-off, auditable from PDF). |
| **2. Strict Unseen-Word Phrase Continuity** | Strictly unseen out-of-vocabulary word pairs on sealed quires & `2,653` circular star/zodiac tokens; `12` traditions equalized to pre-1500 budgets (`38k` words / `4.5k` types) vs. refitted synthetic "Fake Books". | **`3x to 13x`** higher unseen two-word phrase continuity than non-Romance controls (**`6.7x` null** in Medical Latin; Cardan grilles `0.00%`; Finnish `0.05%`, below scrambled sign-table baselines). |
| **3. Five-Witness Paleographic Clarification** | `5` independent human transcriptions (`1940s-2025`) aligned across `5,389` lines and labels (`1,041 -> 62` unanimous lacunae); **0 target-language tie-breaks** on `1,278` previously blanked/ligatured tokens. | **`5.01x` reversed-script control** on exact 0-edit 15th-c. words (**`16.82%` vs. `3.36%`**; `27.23%` vs. `7.59%` with regional variants) under the frozen key. |
| **4. Vision-Blind Genre & Label Alignment** | Quadrants II & III receive **0 image pixels** and **0 section headers**; tested via 10,000 folio permutations and same-folio label-to-paragraph stem pairing. | Verified apothecary/recipe terms concentrate on Bath, Pharma & Recipe leaves (**`31.7` vs. `22.1` per 1,000 words**, `+2.56 sigma`, `p = 0.0071`); diagram labels echo own-leaf prose (`57` vs. `40.6` null). |
| **5. Folio-Locked Grammatical Coherence** | Single historical profile locked per folio across all `5,389` loci (no opportunistic line-by-line dictionary switching). | **`0.0%`** adjacent-line profile switching; **`0.00%`** Medical Latin preposition-case and Veneto article-gender errors. |

## Downloads (Version 1.1)

Open in any two-page spread viewer (**Two-Page Right / Cover Page** mode, enabled automatically) so each left-hand Beinecke vellum plate faces its right-hand edition and translation.

| Edition | Pages | Size | Download | OpenTimestamps |
| :--- | :---: | :---: | :--- | :--- |
| **Archival High-Res PDF** | 849 | 215.7 MB | [**Releases (`v1.1`)**](https://github.com/loqeedy/voynich-book/releases/download/v1.1/voynich_ms408_complete_bilingual_translation_v1.1.pdf) | [`v1.1.pdf.ots`](proofs/voynich_ms408_complete_bilingual_translation_v1.1.pdf.ots) |
| **Compact Web Reader PDF** | 849 | 53.8 MB | [**Releases (`v1.1`)**](https://github.com/loqeedy/voynich-book/releases/download/v1.1/voynich_ms408_complete_bilingual_translation_web_v1.1.pdf) | [`web_v1.1.pdf.ots`](proofs/voynich_ms408_complete_bilingual_translation_web_v1.1.pdf.ots) |
| **Five-Folio Preview PDF** (`f1r, f3r, f71r, f80r, f99v`) | 37 | 5.1 MB | [**`preview/`**](preview/voynich_ms408_translation_preview_5folios.pdf) | [`preview.pdf.ots`](preview/voynich_ms408_translation_preview_5folios.pdf.ots) |
| **Standalone LuaLaTeX Source (`.tar.gz`)** | - | 860 KB | [**Releases (`v1.1`)**](https://github.com/loqeedy/voynich-book/releases/download/v1.1/voynich_ms408_v1.1_latex_source.tar.gz) | [`source.tar.gz.ots`](proofs/voynich_ms408_v1.1_latex_source.tar.gz.ots) |
| **Blind Verification & FAQ Addendum PDF** | 3 | 176 KB | [**`proofs/`**](proofs/voynich_ms408_v1.1_verification_addendum.pdf) · [**`Markdown`**](VERIFICATION_ADDENDUM.md) | [`addendum.pdf.ots`](proofs/voynich_ms408_v1.1_verification_addendum.pdf.ots) |

## Edition Apparatus & Sample Spreads

Each right-hand page pairs four line-numbered quadrants opposite the original vellum leaf: **I. EVA Transcription**, **II. Fifteenth-Century Original** (*Medical Latin*, *Veneto-Paduan*, or *Gallo-Italic*), **III. Literal English Gloss**, and **IV. English Translation**. Verified words appear in upright Roman type; reconstructed stem guesses follow a continuous `0%-100%` colorblind-safe luminance and hue ramp; `[...]` marks the `62` unanimous vellum damage loci. Backmatter includes a **150-headword Concordance (Part II)**, the **Self-Auditable Blind Verification Ledger (Part III)**, a **Thematic Subject & Materia Medica Index**, and **Primary Sources, Witnesses, *Conspectus Siglorum* & Imprint**.

![Editorial Note, Continuous Confidence Scale & Colophon](preview/spread_01_editorial_note_and_colophon.png)
![Folio f1r Opening Treatise Spread](preview/spread_02_f1r_opening_treatise.png)
![Folio f71r Aries Zodiac Medallion Spread](preview/spread_04_f71r_zodiac_aries.png)

## Build from Source & Verify Proofs

Requires `lualatex` (`Libertinus` and `Cormorant Garamond` fonts), Python 3.9+ (`Pillow`), optional `qpdf`, and `opentimestamps-client` (`ots`):

```sh
make scans && make pdf          # add `python3 fetch_beinecke_scans.py --web` first for ~53 MB web build
sha256sum -c proofs/SHA256SUMS.txt
ots verify proofs/v1_1_precommitment_sha256.ots
ots verify proofs/v1_1_full_pipeline_sha256.ots
ots verify proofs/voynich_ms408_complete_bilingual_translation_v1.1.pdf.ots
```
