# Verification targets.
#
#   make check    run everything
#   make lint     ruff check and format check
#   make test     pytest suite under tests/
#   make docs     markdownlint
#   make recipes  validate the recipes and check their generated parts

PYTEST = uv run --no-project --exclude-newer "3 days" --with pytest pytest
# Pinned so a new ruff release cannot change findings or formatting unasked.
RUFF = uvx --exclude-newer "3 days" ruff@0.17.6

.PHONY: check lint test docs recipes

check: lint test docs recipes

lint:
	$(RUFF) check .
	$(RUFF) format --check .

test:
	$(PYTEST) tests

# .npmrc holds the cool-down that npx applies.
docs:
	npx --yes markdownlint-cli2@0.22.1 "**/*.md"

recipes:
	uv run --script tools/check-preset.py
	uv run --script tools/render-recipe.py --check
