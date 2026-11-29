# Book build and check entry points.
# `make proof` / `make release` build the monolith container locally via tools/ci/run.sh.
# `make build` runs in-place (used inside the slim TeX container in CI).
PY ?= python3

.PHONY: help lint test test-all test-toolchain build build-and-verify proof release clean-release image image-tex

help:
	@echo "lint            Run the manuscript lint (gating)"
	@echo "test            Run pure-Python tests (no toolchain)"
	@echo "test-toolchain  Run tests that need pandoc/lualatex/poppler/chktex"
	@echo "build           Build PDF/TXT in-place (no lint, no grammar)"
	@echo "build-and-verify  Build and fail on glyph/citation/reference/asset/trim problems"
	@echo "proof           Full proof via the monolith container (lint + grammar + chktex)"
	@echo "release         Package a release from an approved proof (container)"
	@echo "image / image-tex  Build the monolith / slim container"

lint:
	$(PY) tools/lint.py

test:
	$(PY) -m pytest -m "not toolchain"

test-all:
	$(PY) -m pytest

test-toolchain:
	$(PY) -m pytest -m toolchain

build:
	$(PY) tools/ci/build_edition.py build --no-checks --no-grammar

build-and-verify: build

proof:
	tools/ci/run.sh proof

release:
	tools/ci/run.sh release --approved build/approval/approved.json

clean-release:
	rm -rf build/release

image:
	docker build --pull --tag million-publishing -f tools/ci/Dockerfile tools/ci

image-tex:
	docker build --pull --tag million-publishing-tex -f docker/Dockerfile.tex tools/ci