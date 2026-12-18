.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1658 demo
grafico:
	./bin/ara1658 grafico assets/grafico.svg
serve:
	./bin/ara1658 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1658 grafico .check-grafico.svg
	diff assets/grafico.svg .check-grafico.svg
	rm -f .check-grafico.svg
	./bin/ara1658 demo > /dev/null
	./bin/ara1658 analyze exemplo/rotulo.json > /dev/null
clean:
	rm -rf target __pycache__ node_modules bin/.ara1658-bin .check-grafico.svg
	find . -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null || true
