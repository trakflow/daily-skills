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


def check():
    check_plugin()
    folders = {p.name for p in (ROOT / "skills").iterdir()}
    if folders != EXPECTED:
        raise ValueError(f"Unexpected or missing skills: {sorted(folders ^ EXPECTED)}")
    cases = re.findall(r"^\| ([a-z -]+) \|", read(ROOT / "tests/cases.md"), re.M)
    if set(cases) != EXPECTED | {"grill with docs", "prove setup"}:
        raise ValueError("Check behaviour prompts against the catalogue")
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
