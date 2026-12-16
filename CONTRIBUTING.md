# Contributing to CDOS

1. Search all catalogs for the concept, its abbreviations and alternate spellings.
2. Choose the most specific topic. Keep one widely recognized English name in one file.
3. Use sentence case and preserve standard capitalization for acronyms and proper names.
4. Insert the name in alphabetical order, ignoring case. Indent each line with exactly four spaces so Markdown renders a single copyable block.
5. For a new topic, create `catalogs/topic-name.md` and link it once in the [index](README.md).

Keep catalogs free of headings, bullets, blank lines, links, definitions, examples and product names.
Use UTF-8, single spaces between words and a final newline. Keep private material out of contributions.

## Check your change

Run `python3 scripts/check.py` from the repository root or `py -3 scripts/check.py` on Windows.
The check uses only the Python standard library. It verifies the index, format, ordering and duplicates across all catalogs.
Reviewers check for synonyms and decide whether the term fits its topic.

Open a pull request with a short description of the change. By contributing, you agree to release your contribution under [CC0 1.0](LICENSE).
