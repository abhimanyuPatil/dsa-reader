# Java Collections reader

A static study guide generated from [Collection-Framework.md](Collection-Framework.md). Start with Foundations, then follow the next-chapter links through the course.

## Build and read locally

Use Python 3.10 or newer. From this directory run

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python build.py Collection-Framework.md --output _site
```

Open `_site/index.html` in a browser. To preview over HTTP, run `python -m http.server --directory _site 8000` and open <http://localhost:8000/>.

## Edit the course

Use one `#` heading for the course title. The paragraphs before the first chapter appear on the homepage. Each `##` starts a chapter, each `###` adds an entry to its section outline, and deeper headings stay in the article. Numbering at the start of a chapter title is optional. A spaced em dash separates the short navigation label from the rest of the title. Tables and fenced code blocks are supported. Begin a checkpoint paragraph with `**Checkpoint.**`.

Rebuild after editing. Chapter navigation follows the order in the Markdown. Keep the output directory dedicated to the build.

## Publish with GitHub Pages

Push the source, tests, stylesheet, dependency file and included workflow to the public repository. In **Settings → Pages → Build and deployment**, select **GitHub Actions**. Run **Publish chapter reader** from the Actions tab on the default branch. Later pushes to that branch automatically rebuild and deploy after the tests pass. The deployment summary links to the live course.
