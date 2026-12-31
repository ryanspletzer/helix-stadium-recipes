# Verification targets.
#
#   make check    run everything
#   make lint     ruff check and format check
#   make test     pytest suite under tests/
#   make docs     markdownlint
#   make recipes  validate the recipes and check their generated parts
#   make audit    zizmor over the workflows and dependabot.yml
#   make spell    typos
#   make secrets  betterleaks over the git history

PYTEST = uv run --no-project --exclude-newer "3 days" --with pytest pytest
# Pinned so a new ruff release cannot change findings or formatting unasked.
RUFF = uvx --exclude-newer "3 days" ruff@0.17.8
# Pinned like ruff; each is installed from PyPI under the cool-down.
ZIZMOR = uvx --exclude-newer "3 days" zizmor@1.33.1
TYPOS = uvx --exclude-newer "3 days" typos@1.53.0
BETTERLEAKS = uvx --exclude-newer "3 days" --from betterleaks-cli@2.0.3 betterleaks

.PHONY: check lint test docs recipes audit spell secrets

check: lint test docs recipes audit spell secrets

lint:
	$(RUFF) check .
	$(RUFF) format --check .

test:
	$(PYTEST) tests

# .npmrc holds the cool-down that npx applies.
docs:
	npx --yes markdownlint-cli2@0.25.0 "**/*.md"

# Config is .github/zizmor.yml.
audit:
	$(ZIZMOR) .github/

# Config is .typos.toml.
spell:
	$(TYPOS)

# Every commit, not the working tree: a tree scan also reads ignored files.
secrets:
	$(BETTERLEAKS) git . --redact --no-banner

recipes:
	uv run --script tools/check-preset.py
	uv run --script tools/render-recipe.py --check
