---
name: quire-exhibits
description: Build a paper's figures, tables and listings as the outline record fixes them - plotting scripts that read only results files and write vector PDFs named for the venue, tables a reader can use without the text, inline listings checked against the code, captions that say what to see, all within the venue's exhibit budget. Use when asked to make the figures, build a table, draw a plot for the paper, or write captions.
effort: xhigh
---

# Building the exhibits

An exhibit has to say more than the prose it replaces, because the venue often charges for it in words or pages. It also has to survive the publisher: many magazines and journals redraw line art in their own fonts and palette, and print in grayscale. This skill builds each exhibit the outline record fixes, from results files only.

Done means each figure exists as a vector PDF with the script that draws it, each table is set in the manuscript, each listing is inline and matches the code, every caption is written, `make count` has run, and the log has an entry. Work through without stopping; if the author's last name is needed for a file name and `docs/author.md` lacks it, ask once.

Read the project instructions (the venue's figure rules), the standing instructions, the outline record's Exhibits section, the summaries and results files the exhibits read, and `docs/plan/style-sheet.md`.

## Figures

- Write `experiments/scripts/fig<N>.py` (or the project's equivalent) for each figure. It reads results files and nothing else, and writes a vector PDF to `paper/figures/`, named as the venue requires (some want the author's last name, `<lastname>-fig1.pdf`). Under double-anonymous review, also keep a neutrally named copy for the review build.
- Before writing the script, read the `dataviz` skill if it is installed. Where it conflicts with the venue, the venue wins:
  - coordinate axes and, at most, major grid lines;
  - legible after the publisher redraws it, and distinguishable in grayscale: vary marker and line style as well as colour;
  - no title inside the figure; the caption carries it;
  - axis labels in words, with units;
  - intervals shown wherever the data have them.
- Plot what the outline fixes. If the effect is too small to see on the planned scale, plot the ratio or the difference instead and say so in the caption; do not change the data.
- Clear the author's name from the PDF's metadata.

## Tables

Build each table with the rows and columns the outline record fixes, taking every cell from the results files and records named. A table that doubles as a checklist should be usable without the text: its columns name the thing, what to check, what to record, and the verdict on the article's own examples. Set it at the width the venue's template provides for it, and place it where the outline says.

## Listings

Code listings usually stay inline: a listing in a float costs a float's charge. Check how the class sets verbatim text and use that. Keep each listing short (six to eight lines is typical), write it in neutral notation when the article must not favour one vendor's language, and check it against the code it describes. Make sure no listing sits inside a `figure` or `table` environment.

## Captions

One or two sentences that say what to see, not what the axes are. Name the setting the data come from, and mark upper bounds, assumed values or undecided points the way the figure marks them.

## Finish

Call out each exhibit in the text the way the venue requires ("Figure 1", spelled out, not bold), in order of first mention, if the drafts already exist. Run `make count`, and say what the exhibits cost against the outline's budget. Append a log entry listing each exhibit, its script and the results files it reads.
