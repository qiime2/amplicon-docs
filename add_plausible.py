"""Add Plausible analytics to every page of the built site.

Usage: python add_plausible.py <build directory>

Plausible's per-site tracker at https://stats.rachis.org records nothing until
the inline `plausible.init()` snippet has run, and the MyST book theme's
`analytics_plausible` option can't add that snippet, so `make html` runs this
script on the build output instead. It puts the snippet from the Plausible
dashboard before `</head>` in each HTML file. Remove it once the theme can add
the snippet itself.
"""
import pathlib
import sys

SNIPPET = """\
<!-- Privacy-friendly analytics by Plausible -->
<script async src="https://stats.rachis.org/js/pa-p5_JcoAiqpiYxZTdd4wDZ.js"></script>
<script>
  window.plausible=window.plausible||function(){(plausible.q=plausible.q||[]).push(arguments)},plausible.init=plausible.init||function(i){plausible.o=i||{}};
  plausible.init()
</script>
"""

pages = sorted(pathlib.Path(sys.argv[1]).rglob('*.html'))
for page in pages:
    html = page.read_text(encoding='utf-8')
    if 'https://stats.rachis.org/js/' in html:
        continue
    if '</head>' not in html:
        sys.exit(f'add_plausible.py: no </head> in {page}')
    page.write_text(html.replace('</head>', SNIPPET + '</head>', 1),
                    encoding='utf-8')
print(f'add_plausible.py: Plausible snippet in {len(pages)} pages')
