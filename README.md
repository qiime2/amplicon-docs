# qiime2/docs.qiime2.org

Source for the [QIIME 2](https://qiime2.org) documentation at https://docs.qiime2.org.

This repository was called `amplicon-docs` until December 2026; GitHub redirects the old name's addresses here.
The site is still built into the Read the Docs project `amplicon-docs` (`rtd-slug` in `.github/workflows/build-docs.yaml`), and amplicon-docs.qiime2.org and amplicon-docs.readthedocs.io redirect to docs.qiime2.org.

`404.html` is the site's not-found page, including the notice for links into the retired Sphinx docs (`/2024.10/...` and earlier releases, and `/jupyterbooks/...`).
It is self-contained (inline CSS, JavaScript and logo) because Read the Docs serves it at whatever URL was requested; `make html` copies it to the top of the build output.
Read the Docs takes it from the default version (`stable`), which the direct-upload workflow updates on each push to the newest release branch, so a change to it goes live once it is on that branch.
The page also recognizes an old-docs path under a `/<language>/<version>/` prefix, because the project's "HTML to clean URL" redirect sends a missing `/<page>.html` (such as a page of the old Jupyter Book tutorial) to `/en/stable/<page>/`; for `/jupyterbooks/...` it turns the trailing `/` back into `.html`.
For an old plugin, action or tutorial page, it also suggests the corresponding current page (the plugin's reference page, with the action's anchor, or the entry in the `TUTORIALS` table in its script) once a request to the site shows that page exists in the version being served, and for a plugin with no reference page it points to the rachis Library.
To try it on a pull request's preview build, put the old-docs path after the preview's `/en/<PR number>/` prefix (e.g. `/en/<PR number>/2024.10/tutorials/moving-pictures/`); suggestions then come from the preview's own pages.

`make html` also runs `add_plausible.py` on the build output, after `404.html` and before the data are copied in: it adds the snippet for the Plausible site `docs.qiime2.org` at https://stats.rachis.org to every page, because the book theme's `analytics_plausible` option can't add the inline `plausible.init()` call that the tracker needs.
`404.html` gets the snippet too, and its first script also records a `404` event with the requested path for each visit; the dashboard shows these once the site has a `404` custom-event goal.
The tracker ignores visits from `localhost`, so local builds record nothing; remove the script and its line in the `Makefile` once the theme can add the snippet itself.
