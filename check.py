"""Check the portable skill package with the Python standard library."""
from pathlib import Path
import re

root = Path(__file__).resolve().parent / "skills" / "chat-pstack"
entry = (root / "SKILL.md").read_text(encoding="utf-8")
header, body = entry.removeprefix("---\n").split("\n---\n", 1)
assert re.fullmatch(r"name: chat-pstack\ndescription: .{1,1024}", header)
assert "$chat-pstack" in (root / "agents/openai.yaml").read_text(encoding="utf-8")
links = re.findall(r"\]\((references/[\w-]+\.md)\)", body)
assert len(links) == 5
assert {root / link for link in links} == set((root / "references").glob("*.md"))
topics = set()
for link in links:
    guide = (root / link).read_text(encoding="utf-8")
    if link.endswith("helpers.md"):
        for name in ("sharpen", "how", "why", "architect", "tdd", "unslop"):
            assert name in guide, name
        continue
    row, = [line for line in body.splitlines() if link in line]
    headings = re.findall(r"^## (.+)$", guide.lower(), re.M)
    assert headings == row.split("|")[1].strip().lower().split(", "), link
    topics.update(headings)
assert len(topics) == 22
for path in root.rglob("*"):
    if path.is_file():
        assert not re.search(r"cursor|bugbot|claude|/add-plugin|\.mdc\b|TODO",
                             path.read_text(encoding="utf-8"), re.I), path
print("OK: 22 playbooks, 5 references, metadata and portability checks passed.")
