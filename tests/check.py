"""Check this collection using only files shipped with Daily Skills."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = set("""
what why how teach grill map survey prototype compare challenge
guide team solve improve reflect handoff triage spec tickets build
debug tdd refactor review prove
""".split())

# Each case ID is the skill name followed by a stable scenario name.
# Keep the mode explicit so a docs or setup case cannot silently lose it.
SCENARIOS = {
    "what": "plain",
    "why": "origin",
    "how": "retry",
    "teach": "practice",
    "grill": "refunds bulletin workshop cancellation",
    "grill with docs": "parcel glossary adr",
    "map": "dependency",
    "survey": "roles shared-scenario",
    "prototype": "offline",
    "compare": "flows",
    "challenge": "duplicate",
    "guide": "setup",
    "team": "review substitute timeout",
    "solve": "ledgers",
    "improve": "latency",
    "reflect": "incident",
    "handoff": "import timeout",
    "triage": "readiness",
    "spec": "export unnamed",
    "tickets": "export unrelated",
    "build": "ticket seats rounding local existing",
    "debug": "receipts",
    "tdd": "pages history executable output",
    "refactor": "rounding",
    "review": "pagination coverage",
    "prove": "contents empty",
    "prove setup": "manual",
}


def read(path):
    return path.read_text(encoding="utf-8-sig")


def check_plugin():
    """Check the installation names in the README and the shared skill root."""
    manifests = ROOT / ".claude-plugin"
    market = json.loads(read(manifests / "marketplace.json"))
    plugin = json.loads(read(manifests / "plugin.json"))
    if market["name"] != "daily-skills" or len(market["plugins"]) != 1:
        raise ValueError("Expected one plugin in the daily-skills marketplace")
    entry = market["plugins"][0]
    if entry["name"] != plugin["name"] or plugin["name"] != "daily" or entry["source"] != "./":
        raise ValueError("Expected daily@daily-skills at the repository root")
    if not re.fullmatch(r"\d+\.\d+\.\d+", plugin["version"]) or "version" in entry:
        raise ValueError("Keep the release version in plugin.json only")
    if "skills" in entry or "skills" in plugin:
        raise ValueError("Use automatic discovery of the shared skills directory")


def check_skill(path):
    """Check the one file a user copies. No catalogue or sibling reads here."""
    if not path.is_file() or path.is_symlink() or path.resolve() != path.absolute():
        raise ValueError(f"Expected a local, regular skill file: {path}")
    text = read(path)
    # This collection uses a deliberately small, quoted frontmatter format.
    header = re.match(r'---\nname: ([a-z-]+)\ndescription: (".*")\n---\n', text)
    if not header or header[1] != path.parent.name or not json.loads(header[2]).strip():
        raise ValueError(f"Invalid skill metadata in {path}")
    if not text[header.end():].strip():
        raise ValueError(f"Empty instructions in {path}")
    if text[header.end():].lstrip().splitlines()[0] != f"# {header[1].upper()}":
        raise ValueError(f"Heading disagrees with skill name in {path}")
    # Catch common ways of importing instructions. Prose still needs human review.
    patterns = (
        r"\]\s*\(\s*(?!#)\S",                       # Markdown links and images
        r"^\s*\[[^\]]+\]:\s*(?!#)\S",              # reference-style targets
        r"\b(?:[a-z][a-z0-9+.-]*://|file:/{1,3})", # bare URLs and file URIs
        r"\b(?:href|src)\s*=",                     # HTML resources
        r"(?:\.\.[/\\]|[a-z]:[/\\]|\b\S+\.md\b)", # file references
        r"\b(?:load|invoke|install|import)\s+(?:the\s+)?[\w.-]+\s+skill\b",
    )
    for pattern in patterns:
        for match in re.finditer(pattern, text, re.I | re.M):
            # GRILL can create a glossary in the user's project. Reads still count.
            if (header[1] == "grill" and match[0] == "GLOSSARY.md"
                    and text[:match.start()].endswith("create `")
                    and text[match.end():].startswith("`")):
                continue
            line = text.count("\n", 0, match.start()) + 1
            raise ValueError(f"Check possible dependency at {path}:{line}: {match[0]}")


def check_cases(text):
    expected = {
        f"{mode.split()[0]}-{scenario}": mode
        for mode, scenarios in SCENARIOS.items()
        for scenario in scenarios.split()
    }
    if set(expected.values()) != EXPECTED | {"grill with docs", "prove setup"}:
        raise ValueError("Check behaviour scenarios against the catalogue")
    seen = set()
    for number, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line.startswith("|") or line.startswith(("| ID |", "|---")):
            continue
        cells = [cell.strip() for cell in line[1:-1].split("|")]
        if not line.endswith("|") or len(cells) != 4 or not all(cells):
            raise ValueError(f"Malformed behaviour case on line {number}")
        case_id, mode, _, _ = cells
        if case_id in seen:
            raise ValueError(f"Duplicate behaviour case: {case_id}")
        if case_id not in expected or expected[case_id] != mode:
            raise ValueError(f"Unexpected behaviour case or mode: {case_id} ({mode})")
        seen.add(case_id)
    missing = expected.keys() - seen
    if missing:
        raise ValueError(f"Missing behaviour cases: {', '.join(sorted(missing))}")
    return seen


def check():
    check_plugin()
    folders = {p.name for p in (ROOT / "skills").iterdir()}
    if folders != EXPECTED:
        raise ValueError(f"Unexpected or missing skills: {sorted(folders ^ EXPECTED)}")
    cases = check_cases(read(ROOT / "tests/cases.md"))
    for name in sorted(EXPECTED):
        path = ROOT / "skills" / name / "SKILL.md"
        if set(path.parent.iterdir()) != {path}:
            raise ValueError(f"Expected just SKILL.md in {path.parent}")
        check_skill(path)
        for catalogue in ("README.md", "SOURCES.md"):
            if f"[{name}](skills/{name}/SKILL.md)" not in read(ROOT / catalogue):
                raise ValueError(f"Missing {name} in {catalogue}")
    for doc in [*ROOT.glob("*.md"), *(ROOT / "tests").rglob("*.md")]:
        for link in re.findall(r"\]\(([^\s)]+)\)", read(doc)):
            if link.startswith(("https://", "http://", "#")):
                continue
            target = (doc.parent / link.split("#")[0]).resolve()
            if ROOT not in target.parents or not target.exists():
                raise ValueError(f"Missing or external file in {doc}: {link}")
    print(f"Daily Skills passed: daily@daily-skills, {len(folders)} single-file skills, {len(cases)} behaviour cases listed, local documentation links.")


if __name__ == "__main__":
    check()
