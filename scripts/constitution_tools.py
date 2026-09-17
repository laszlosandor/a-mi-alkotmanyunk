"""Shared, dependency-free readers for the completed bilingual draft (Python 3.9+)."""

import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_UNITS = {"Preamble"} | {str(n) for n in range(1, 102)}


def unit_key(unit):
    return 0 if unit == "Preamble" else int(unit)


def split_frontmatter(text, name):
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)(.*)\Z", text, re.S)
    if not match:
        raise ValueError("{}: missing or malformed frontmatter".format(name))
    return match.group(1), match.group(2).strip()


def scalar(frontmatter, key):
    matches = re.findall(r"^{}:[ \t]*(.*)$".format(re.escape(key)), frontmatter, re.M)
    if len(matches) != 1:
        raise ValueError("expected exactly one top-level {} field".format(key))
    return matches[0].strip().strip("'\"")


def load_units(directory, read_text=None):
    """Return all units, refusing omissions/duplicates before callers can overwrite keys."""
    read_text = read_text or (lambda path: path.read_text(encoding="utf-8"))
    units = {}
    errors = []
    for path in sorted(directory.glob("*.md")):
        if path.name == "README.md":
            continue
        try:
            text = read_text(path)
            frontmatter, body = split_frontmatter(text, path.name)
            unit = scalar(frontmatter, "article")
            if unit not in EXPECTED_UNITS:
                raise ValueError("unexpected article {!r}".format(unit))
            if unit in units:
                raise ValueError("duplicate article {} (also {})".format(unit, units[unit]["path"].name))
            units[unit] = {"path": path, "text": text, "fm": frontmatter, "body": body}
        except ValueError as error:
            errors.append("{}/{}: {}".format(directory.name, path.name, error))
    missing = EXPECTED_UNITS - set(units)
    if missing:
        errors.append("{}: missing units {}".format(directory.name, ", ".join(sorted(missing, key=unit_key))))
    if errors:
        raise ValueError("\n".join(errors))
    return units


def hashes(unit):
    """Hash complete source and body separately; a draft status is never a revision ID."""
    return {key + "_sha256": hashlib.sha256(unit[field].encode("utf-8")).hexdigest()
            for key, field in (("source", "text"), ("body", "body"))}


def _number_set(expression):
    # Expand bounded numeric ranges before extracting the remaining list items.
    found = set()
    def expand(match):
        start, end = int(match.group(1)), int(match.group(2))
        if end < start or end - start > 1000:
            raise ValueError("invalid article range {}".format(match.group(0)))
        found.update(str(number) for number in range(start, end + 1))
        return ""
    rest = re.sub(r"(\d+)\.?\s*(?:[–—-]|to|through)\s*(\d+)\.?", expand, expression)
    found.update(re.findall(r"\d+[a-z]?", rest))
    return found


def prose_references(body, language="en", own_unit=None):
    """Recognize article numbers, shared-noun lists, ranges, and Hungarian suffixes.

    Paragraph/item numbers are not article references. Headings are excluded,
    as are self-references, matching references_articles' established convention.
    """
    body = re.sub(r"^#{1,6} .*?$", "", body, flags=re.M)
    found = set()
    if language == "hu":
        number = r"\d+[a-z]?\.?"
        separator = r"(?:\s*[,–—-]\s*(?:(?:és|vagy|valamint)\s+)?(?:az?\s+)?|\s+(?:és|vagy|valamint)\s+(?:az?\s+)?)"
        expression = number + r"(?:" + separator + number + r")*"
        for match in re.finditer(r"(?<![\w.])(" + expression + r")\s+cikk\w*", body):
            found.update(_number_set(match.group(1)))
    else:
        # Strip subparagraph selectors so Article 24(3)(a) supplies only 24.
        body = re.sub(r"(?<=\d)(?:\([0-9a-z]+\))+", "", body)
        number = r"\d+[a-z]?"
        separator = r"(?:\s*[,–—-]\s*(?:(?:and|or)\s+)?|\s+(?:and|or|to|through)\s+)"
        expression = number + r"(?:" + separator + number + r")*"
        for match in re.finditer(r"\bArticles?\s+(" + expression + r")", body):
            found.update(_number_set(match.group(1)))
    found.discard(own_unit)
    return found
