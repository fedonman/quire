# Build the manuscript and check it against the venue's limits.
# quire-venue switches LATEXMK to -lualatex or -xelatex when the template needs it.

MAIN    := main
BUILD   := build
LIMITS  := ../docs/call/limits.toml
LATEXMK := latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=$(BUILD)
CHECK   := python3 -I tools/limits.py $(MAIN).tex --limits $(LIMITS)

.PHONY: all pdf watch count review final style supplement diff clean distclean

all: pdf

pdf:
	$(LATEXMK) $(MAIN).tex

watch:
	$(LATEXMK) -pvc -view=none $(MAIN).tex

# Words, pages, abstract, title, references and pending markers against limits.toml.
# The check runs even when the build stops, as it does before the first \cite
# with some templates; words are then counted from the sources alone.
count:
	-@$(LATEXMK) $(MAIN).tex > /dev/null 2>&1 || echo "note: the build stopped (see build/$(MAIN).log); counting the sources"
	@$(CHECK) --bbl $(BUILD)/$(MAIN).bbl --pdf $(BUILD)/$(MAIN).pdf

# The anonymized review build, build/review.pdf: main.tex leaves out whatever
# names the authors when \reviewbuild is defined (see the \ifreview switch there).
review:
	$(LATEXMK) -jobname=review -usepretex='\def\reviewbuild{}' $(MAIN).tex
	@$(CHECK) --bbl $(BUILD)/review.bbl --pdf $(BUILD)/review.pdf
	@pdfinfo $(BUILD)/review.pdf | grep -E '^(Title|Author|Creator|Producer|Subject|Keywords):' || true

# The gate for the submitted version: every limit, and no pending marker.
final: pdf
	@$(CHECK) --bbl $(BUILD)/$(MAIN).bbl --pdf $(BUILD)/$(MAIN).pdf --strict --final

# Candidates for the mechanical style checks; each needs a human read.
# One file: python3 -I tools/stylecheck.py sections/<file>.tex
style:
	@python3 -I tools/stylecheck.py --config tools/stylecheck.toml sections

# A supplement (proofs, extra results) built apart from the article, if supplement.tex exists.
supplement:
	$(LATEXMK) supplement.tex

# A PDF that marks every change since a git revision: make diff REV=<commit>.
diff:
	@test -n "$(REV)" || { echo "usage: make diff REV=<commit>"; exit 2; }
	latexdiff-vc --git --flatten --force -r $(REV) $(MAIN).tex
	$(LATEXMK) -jobname=diff $(MAIN)-diff$(REV).tex
	rm -f $(MAIN)-diff$(REV).tex

clean:
	latexmk -c -outdir=$(BUILD) $(MAIN).tex

distclean:
	rm -rf $(BUILD)
