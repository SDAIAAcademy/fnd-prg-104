# Installing regtidy in a fresh environment

The commands, from the lab folder, in PowerShell (in bash, write `../fresh/bin/python` for the
interpreter):

    uv build
    uv venv ../fresh
    uv pip install --python ../fresh dist/regtidy-0.3.0-py3-none-any.whl pytest
    mkdir ../fresh-tests
    cp -r tests ../fresh-tests/tests
    cd ../fresh-tests
    ../fresh/Scripts/python -c "import regtidy; print(regtidy.__file__)"
    ../fresh/Scripts/python -m pytest -q

What each showed:

- `uv build` wrote `dist/regtidy-0.3.0.tar.gz` and `dist/regtidy-0.3.0-py3-none-any.whl`. The
  wheel holds `regtidy/` and its seven modules plus the metadata; no tests and no data.
- `regtidy.__file__` printed a path under `fresh/Lib/site-packages/regtidy/`, not under `src/`.
- The whole suite passed against the installed package.

Why it matters: run from the lab folder, the tests could import the code from `src/` even if the
package were broken, for example a module left out of the wheel. In a folder holding only the
tests, the one regtidy Python can find is the installed one, so a passing run shows that what
users install works.
