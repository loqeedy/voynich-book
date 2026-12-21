# The Voynich Manuscript (Beinecke MS 408)
### Facing Facsimile, Diplomatic Translation & English Interpretation - Version 1.0

**Author:** `loqeedy`  
**Edition:** First Edition - Version 1.0 (`2026-12-21`)  
**License:** [CC BY-NC-SA 4.0](LICENSE) (book, translations & interpretations) · [MIT](LICENSE) (build scripts) · [SIL OFL 1.1](OFL_FONT_NOTICE.txt) (`VoynichEVA.ttf`)

This repository provides the complete LuaLaTeX source, cryptographic OpenTimestamps proofs, and facing-spread edition of **Beinecke MS 408** (the Voynich Manuscript), translating all **227 extant folio panels** (`4,357` prose and circular ring lines plus `1,032` diagram and apothecary jar labels across `825` pages / `412` two-page spreads).

---

## Download the Complete Book (Version 1.0)

Open the PDF in any two-page spread viewer (**Two-Page Right / Cover Page** mode; enabled automatically in standard desktop PDF readers) so every left-hand vellum leaf sits directly opposite its right-hand translation.

| Edition | Pages | Size | Download | OpenTimestamps Proof |
| :--- | :---: | :---: | :--- | :--- |
| **Complete Book - Archival High-Res PDF** | 825 | 213.3 MB | [**Download from Releases (`v1.0`)**](https://github.com/loqeedy/voynich-book/releases/download/v1.0/voynich_ms408_complete_bilingual_translation_v1.0.pdf) | [`v1.0.pdf.ots`](proofs/voynich_ms408_complete_bilingual_translation_v1.0.pdf.ots) |
| **Complete Book - Compact Web Reader PDF** | 825 | 51.5 MB | [**Download from Releases (`v1.0`)**](https://github.com/loqeedy/voynich-book/releases/download/v1.0/voynich_ms408_complete_bilingual_translation_web_v1.0.pdf) | [`web_v1.0.pdf.ots`](proofs/voynich_ms408_complete_bilingual_translation_web_v1.0.pdf.ots) |
| **Five-Folio Sample Preview PDF** (`f1r, f3r, f71r, f80r, f99v`) | 31 | 5.0 MB | [**View / Download (`preview/`)**](preview/voynich_ms408_translation_preview_5folios.pdf) | [`preview.pdf.ots`](preview/voynich_ms408_translation_preview_5folios.pdf.ots) |
| **Standalone LuaLaTeX Source Bundle (`.tar.gz`)** | - | 785 KB | [**Download from Releases (`v1.0`)**](https://github.com/loqeedy/voynich-book/releases/download/v1.0/voynich_ms408_v1.0_latex_source.tar.gz) | [`source.tar.gz.ots`](proofs/voynich_ms408_v1.0_latex_source.tar.gz.ots) |

---

## Sample Facing Spreads

### Editorial Note, Confidence Scale & Colophon (`Pages ii-iii`)
![Editorial Note and Contents](preview/spread_01_editorial_note_and_colophon.png)

### Opening Treatise Leaf - Folio `f1r` (`Currier A` Medical Latin)
![Folio f1r Spread](preview/spread_02_f1r_opening_treatise.png)

### Herbal Entry - Folio `f3r` (`Currier A` Medical Latin)
![Folio f3r Spread](preview/spread_03_f3r_herbal.png)

### Zodiac Medallion (Aries) - Folio `f71r` (`Currier B` Fifteenth-Century Veneto-Paduan)
![Folio f71r Spread](preview/spread_04_f71r_zodiac_aries.png)

### Part II: Selective Concordance & Core Vocabulary Glossary
![Selective Concordance Spread](preview/spread_05_concordance.png)

---

## Structure of the Edition

- **Languages of the Codex:** Across its five scribal hands, MS 408 records two closely paired fifteenth-century Northern Italian scholarly and workshop registers: compressed **Fifteenth-Century Medical Latin** (`Currier A`, Herbal-A and Pharmaceutical prose) and **Fifteenth-Century Northern Italian** vernacular (**Veneto-Paduan** and **Gallo-Italic**, `Currier B`, covering the Balneological treatise, Starred Recipes, Astronomical/Zodiac diagrams, and vernacular apothecary jar labels).
- **Four-Quadrant Right-Hand Apparatus:** Each right-hand page opens with a visual and codicological synopsis of the facing vellum leaf and divides the page into four line-aligned quadrants:
  - **Quadrant I (Top-Left):** Diplomatic **EVA Transcription**
  - **Quadrant II (Top-Right):** **Fifteenth-Century Original** (`Medical Latin`, `Veneto-Paduan`, or `Gallo-Italic`)
  - **Quadrant III (Bottom-Left):** Word-for-word **Literal English Gloss**
  - **Quadrant IV (Bottom-Right):** Continuous **Contextual English Interpretation** integrating the text with the folio's botanical, astrological, balneological, or pharmaceutical illustrations
- **Colorblind-Safe Word-Guess Confidence Scale:** Verified fifteenth-century readings appear in upright Roman serif; reconstructed word guesses are highlighted on a three-tier colorblind-safe Okabe-Ito / Paul Tol palette paired with distinct underline strokes (**solid blue** for high-confidence `50%+` lexical/orthographic matches, **dashed amber** for `30-49%` consonant-skeleton or abbreviated matches, **dotted plum** for `<30%` exploratory reconstructions, and **dotted slate italic** for grammatical/contextual smoothing phrases); physical vellum damage appears as `[...]`.
- **Frontmatter & Backmatter:** Includes a clickable **Complete Folio & Quire Register** (`f1r` to `f116v`), codicological documentation of the 14 historically missing leaves (`f12`, `f59-f64`, `f74`, `f91-f92`, `f97-f98`, `f109-f110`) and multi-sheet foldouts, diplomatic notes on non-cipher marginalia (`f17r`, `f66r`, `f70v2-f73v`, `f116v`), and a **150-headword Selective Concordance** in Part II with Voynich script glyphs and clickable cross-quire citations.

---

## Reproducing the Complete PDF from Source

Requirements: a modern `lualatex` installation with the open-source `Libertinus` and `Cormorant Garamond` OpenType font families, Python 3.9+ with `Pillow`, and (optional) `qpdf` for deterministic PDF linearization.

```sh
# 1. Fetch and EXIF-scrub all 227 public-domain folio images from Yale Beinecke IIIF into ./scans/
make scans

# 2. Compile the 825-page two-page facing-spread PDF (runs two LuaLaTeX passes)
make pdf
```

To build the compact ~51.5 MB Web Reader edition instead of the 213.3 MB archival edition, run `python3 fetch_beinecke_scans.py --web` prior to `make pdf`.

---

## Verifying SHA-256 Checksums & OpenTimestamps Proofs

All Version 1.0 release files are anchored via SHA-256 digests and detached [OpenTimestamps](https://opentimestamps.org) (`.ots`) proofs in [`proofs/`](proofs/):

```sh
sha256sum -c proofs/SHA256SUMS.txt
ots verify proofs/voynich_ms408_complete_bilingual_translation_v1.0.pdf.ots
ots verify proofs/voynich_ms408_complete_bilingual_translation_web_v1.0.pdf.ots
ots verify proofs/voynich_ms408_v1.0_latex_source.tar.gz.ots
ots verify proofs/SHA256SUMS.txt.ots
```
