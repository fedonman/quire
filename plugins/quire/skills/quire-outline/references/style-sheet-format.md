# Style sheet format

`docs/plan/style-sheet.md`. The drafting steps follow it word for word; the integration step uses it to find drift between sections.

```markdown
# Style sheet

## Terms
| Concept | Use | Avoid |
|---|---|---|
| <one concept> | <the one term, and its short form if any> | <synonyms a draft might reach for> |

## Notation
| Symbol | Meaning | Typeset as | In prose |
|---|---|---|---|

## Units and numbers
How each unit is set with the packages the template loads (check the class and style files), how intervals and percentages are written, and the venue's rule for numbers in words.

## Acronyms
| Acronym | Expansion | First defined in the abstract | First defined in the body |
|---|---|---|---|

## Version-pinned systems
| System | How the text names it | Version and date | Source note |
|---|---|---|---|

## Analogies
The comparisons the article uses to explain its ideas to the venue's reader, one per idea, so every section uses the same one. An analogy that needs a citation takes a reference slot; say which.

## The shared shape
The phrases each part ends with, if the outline gives the parts a shared shape.

## Things not to write
Constructions and claims the article must not make, with the reason (an overclaim the evidence does not support, a word the author ruled out, a framing a record rejected).
```

Every term under "Avoid" also goes into `avoid` in `paper/tools/stylecheck.toml`.
