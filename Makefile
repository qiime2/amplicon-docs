autodoc:
	q2doc autodoc --singlepage --output references docs

html:
	cd docs && Q2DOC_BASE_COMMAND='qiime' jupyter book build --html
	cp 404.html docs/_build/html/404.html
	python add_plausible.py docs/_build/html
	cp -r docs/data/ docs/_build/html/data/

fast-preview:
	cd docs && Q2DOC_FASTMODE= jupyter book build --html
	cp -r docs/data/ docs/_build/html/data/
	cp 404.html docs/_build/html/404.html

preview:
	cd docs && Q2DOC_BASE_COMMAND='qiime' Q2DOC_PREVIEW= jupyter book build --html
	cp -r docs/data/ docs/_build/html/data/
	cp 404.html docs/_build/html/404.html

serve:
	npx serve docs/_build/html/ -p 4000

clean:
	rm -rf docs/_build/html/
	rm -rf docs/references/plugins/
	rm -rf docs/references/artifacts/
	rm -rf docs/q2doc.bib
