# Makefile for The Voynich Manuscript (Beinecke MS 408) - Version 1.1
# Author: loqeedy

TEX = voynich_ms408_complete_bilingual_translation.tex
PDF = voynich_ms408_complete_bilingual_translation.pdf

.PHONY: all scans pdf clean

all: scans pdf

scans:
	python3 fetch_beinecke_scans.py --out scans --workers 6

pdf:
	SOURCE_DATE_EPOCH=1797897600 FORCE_SOURCE_DATE=1 lualatex --interaction=nonstopmode --halt-on-error $(TEX)
	SOURCE_DATE_EPOCH=1797897600 FORCE_SOURCE_DATE=1 lualatex --interaction=nonstopmode --halt-on-error $(TEX)
	@if command -v qpdf >/dev/null 2>&1; then \
		qpdf --deterministic-id --linearize $(PDF) $(PDF).tmp && mv $(PDF).tmp $(PDF); \
	fi

clean:
	rm -f *.aux *.log *.out *.toc
