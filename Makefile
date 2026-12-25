SHELL := bash
# Only the OpenCode Go subscription provider is usable here right now:
# the OpenAI account has no credits and the OpenCode Console key is expired.
# `opencode run -m <id> "Reply OK"` is a quick way to check a provider.
MODEL ?= opencode-go/gpt-6-luna
VERSION ?= p3
FILL ?= $(MODEL)
LAYOUT ?= stack
TAG ?= $(shell TZ=Europe/Budapest date +%F)
REMOTE ?= origin
SIGNING_KEY ?=
A ?=
B ?=
C ?=
D ?=
CH ?=
MERGE ?=
FORCE ?=
ALLOW_REF ?=
STATIC ?=

.PHONY: extract check status draft adopt review scan epub cover tag release refs refs-check context context-check lint help

help:
	@echo "make extract              extract english.epub -> src/en + segments"
	@echo "make reindex              rebuild state/segments.json from src/en"
	@echo "make draft MODEL=...      translate missing chapters into drafts/"
	@echo "make adopt MODEL=...      adopt drafts into src/hu/"
	@echo "make review [CH=...]      interactive review"
	@echo "                          A=... B=... show draft variants; v toggles"
	@echo "                          MERGE=1 skips the write prompt, FORCE=1"
	@echo "                          overwrites reviewed blocks, STATIC=1 prints"
	@echo "make scan                 consistency report -> state/scan.md"
	@echo "make epub                 build Hungarian + bilingual EPUBs"
	@echo "                          -draft if unreviewed, -piszkozat if filled"
	@echo "                          FILL= disables filling; LAYOUT=columns"
	@echo "                          for side-by-side blocks; BOOK_TAG=..."
	@echo "                          overrides the version metadata"
	@echo "make cover                rebuild meta/cover-hu.jpg from the textless"
	@echo "                          artwork (fetches EB Garamond on first use)"
	@echo "make tag                  force-set local unsigned date tag ($(TAG))"
	@echo "                          (agent machine; do not push it)"
	@echo "make release [TAG=...]    sign the date tag with PGP, push it, and"
	@echo "                          trigger the GitHub release workflow"
	@echo "make status               progress table"
	@echo "make refs                 list imported translations (refs/)"
	@echo "make refs-check           verify import provenance and hashes"
	@echo "make context              show the frozen translation context"
	@echo "make context-check        fail if a draft was made under another context"
	@echo "make lint                 lint drafts (footnotes, doubled articles, placeholders)"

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

adopt:
	./tools/book adopt $(MODEL) $(CH) --version $(VERSION)

review:
	./tools/book review $(A) $(B) $(C) $(D) $(CH) --version $(VERSION) \
		$(if $(MERGE),--merge) $(if $(FORCE),--force) \
		$(if $(ALLOW_REF),--allow-ref) $(if $(STATIC),--static)

scan:
	MODEL=$(MODEL) ./tools/scan.sh

epub:
	./tools/book build $(if $(FILL),--fill $(FILL) --version $(VERSION)) \
		--layout $(LAYOUT)

cover:
	./tools/cover

tag:
	git tag -f -a "$(TAG)" -m "$(TAG)"
	@echo "local unsigned tag $(TAG) set; do not push it:" \
		"run 'make release' on the signing machine"

release:
	TAG=$(TAG) REMOTE=$(REMOTE) SIGNING_KEY=$(SIGNING_KEY) ./tools/release.sh

refs:
	./tools/book refs

refs-check:
	./tools/book refs verify

context:
	./tools/book context

context-check:
	./tools/book context --strict

lint:
	./tools/book lint $(if $(filter command line environment,$(origin MODEL)),--model $(MODEL) --version $(VERSION)) $(CH)
