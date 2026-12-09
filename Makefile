.PHONY: serve lint shots check

## Static server on http://localhost:8000 (PORT= to override)
serve:
	python3 tools/serve.sh

## Anti-slop + validity lint on index.html
lint:
	python3 tools/lint.py index.html

## Desktop + mobile screenshots into shots/
shots:
	bash tools/screenshot.sh shots

## lint + shots (the post-edit ritual)
check: lint shots