# Note format

`docs/literature/notes/<key>.md`. The checkers read the field names and section headings, so keep them exactly.

```markdown
# <key>

- Citation: <all authors, "Title," venue, volume, issue, pages, month year>. <Preprint status as of the date: version, whether a published version exists.>
- DOI/URL: <DOI>; <URL>; PDF: pdfs/<key>.pdf (<which version>)
- Read by: agent, <YYYY-MM-DD>
- Read: <the sections and pages actually read, and what was only skimmed>
- Version: <software only: the release or tag, the commit hash, and a permalink to the file at that commit>

## What the work shows

Two or three paragraphs: what the work does, how, and the findings that matter to this article.

## Claims we would cite it for

1. <One claim per item, as the article might state it, with the page, section, figure or equation: (p. 4, Sec. D, Fig. 4b). Numbers exactly as printed, with their intervals.>
2. ...

## Quotes

- "<verbatim passage, as printed, including its typography>" (p. N)
- "<a passage from a source file>" (L33-L35)

## Limitations

What the work does not show or cannot support: preprint status, scope, sample size, fitted parameters, what it never measured.

## Bears on

- <Claim ID from the topic record>: supports | threatens | background. <One or two sentences saying how, with the page.>
```

Rules:

- `Read by: agent` until the author has read the work; only the author changes it to `author`, with the date.
- Never write a note from the abstract alone. A work you could not fetch stays `candidate` in the index, with its URL and the reason.
- Pages are pages of the saved PDF counted from 1; give the printed page in brackets where it differs: `p. 5 [Nature p. 924]`.
- For a web page or source file, save a dated snapshot as `pdfs/<key>.pdf` (headless Chromium's `--print-to-pdf`, or any converter available) and cite line numbers of the file at the pinned commit.
- A claim the article may make about the work must appear under "Claims we would cite it for" before a draft cites it for that claim. Add the item, with its page, when a later step needs one.
