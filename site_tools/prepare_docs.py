"""Copy the repository's Markdown into build/docs/ so MkDocs can render it as a website.

The Markdown files stay the single source of truth: edit them as usual, and the
website is rebuilt from them. Links to non-Markdown files (e.g. LICENSE, .py
scripts) are rewritten to point at the file on GitHub.

Run:  python site_tools/prepare_docs.py && mkdocs serve
"""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "build" / "docs"
REPO_URL = "https://github.com/Elizabeth88Busingye/Cyber-Security-and-Artficial-Intelligence/blob/main/"
INCLUDE = ["README.md", "LICENSE-CONTENT.md", "SOURCES_POLICY.md", "ETHICS.md",
           "CONTRIBUTING.md", "curriculum", "labs", "resources"]
HOME_FRONT_MATTER = "---\ntemplate: home.html\nhide:\n  - toc\n---\n\n"
LINK_RE = re.compile(r"\]\(([^)#\s]+)(#[^)]*)?\)")


def rewrite_links(text: str, src: Path) -> str:
    def fix(m):
        target, anchor = m.group(1), m.group(2) or ""
        if re.match(r"^[a-z]+:", target):          # http:, https:, mailto:
            return m.group(0)
        resolved = (src.parent / target).resolve()
        if resolved.is_dir() and (resolved / "README.md").is_file():
            # Folder links work on GitHub; MkDocs needs the page itself.
            return f"]({target.rstrip('/')}/README.md{anchor})"
        if resolved.is_file() and resolved.suffix != ".md":
            return f"]({REPO_URL}{resolved.relative_to(ROOT).as_posix()}{anchor})"
        return m.group(0)
    return LINK_RE.sub(fix, text)


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir(parents=True)
    for item in INCLUDE:
        src = ROOT / item
        files = [src] if src.is_file() else sorted(src.rglob("*.md"))
        for f in files:
            dest = OUT / f.relative_to(ROOT)
            dest.parent.mkdir(parents=True, exist_ok=True)
            text = rewrite_links(f.read_text(encoding="utf-8"), f)
            if f == ROOT / "README.md":
                # The home page uses the animated hero template in site_tools/overrides/.
                text = HOME_FRONT_MATTER + text
            dest.write_text(text, encoding="utf-8")
    print(f"Prepared {sum(1 for _ in OUT.rglob('*.md'))} Markdown pages in {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
