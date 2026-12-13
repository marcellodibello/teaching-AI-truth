# Course website

This folder is the course website. It is the only part of the seminar folder
that goes to GitHub.

**To update the site:** edit `Syllabus_v2.md`, then commit and push in GitHub
Desktop. About a minute later the page is live with your changes.

**Course details at the top of `Syllabus_v2.md`** (between the two `---` lines):
`short title` is the label at the top left of the bar; `meets`, `room`,
`instructor`, `email` and `office hours` appear under the title with small
icons. Edit them each term; delete a line to hide it.

**How headings become the page**
- `# Title` (the first one): the page title.
- `# Section` (every other one): a section with its own link in the top bar,
  for example `# Schedule`, `# Assignments`, `# Policies`.
- `## Unit II — Truth`: a unit divider inside a section.
- `## Wk 5 - Feb 9, 2027`: a week. The first **bold line** under it is the
  week's title. Weeks get an "at a glance" list at the top of their section and
  previous/next links.

**Files**
- `Syllabus_v2.md`: the syllabus (the only file you normally edit)
- `style.css`: the look (fonts, colours, spacing)
- `assignments/`: one Markdown file per exercise with full instructions (for example `week03-stochastic-parrots.md`); each becomes its own page, linked from the week in the syllabus as `assignments/<file name>.html`
- `emblem.svg`: the picture beside the title (replace it to change the picture, delete it to show none)
- `template.html`: the page frame
- `build.py`: turns the Markdown into the page
- `.github/workflows/publish.yml`: tells GitHub to run `build.py` and publish

**Optional preview on your own computer:** `pip install markdown`, then
`python3 build.py`, and open `_site/index.html`.
