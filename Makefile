SHELL := /bin/bash
MODEL ?= openai/gpt-5.6
VERSION ?= p1
A ?= openai/gpt-5.6
B ?= opencode/gemini-3.7-flash
CH ?=

.PHONY: extract check status draft compare adopt review scan epub help

help:
	@echo "make extract              extract english.epub -> src/en + segments"
	@echo "make reindex              rebuild state/segments.json from src/en"
	@echo "make draft MODEL=...      translate missing chapters into drafts/"
	@echo "make compare A=... B=...  side-by-side terminal comparison"
	@echo "make adopt MODEL=...      adopt drafts into src/hu/"
	@echo "make review [CH=...]      interactive review"
	@echo "make scan                 consistency report -> state/scan.md"
	@echo "make epub                 check + build + epubcheck"
	@echo "make status               progress table"

extract:
	./tools/book extract english.epub

reindex:
	./tools/book reindex

check:
	./tools/book check $(CH)

status:
	./tools/book status

draft:
	MODEL=$(MODEL) PROMPT_VERSION=$(VERSION) ./tools/draft.sh $(CH)

compare:
	./tools/book compare $(A) $(B) $(CH) --version $(VERSION)

adopt:
	./tools/book adopt $(MODEL) $(CH) --version $(VERSION)

review:
	./tools/book review $(CH)

scan:
	MODEL=$(MODEL) ./tools/scan.sh

epub:
	./tools/book build
