"""Fill in license and last-update columns from the Hugging Face, GitHub and arXiv APIs.

python3 update.py           rewrite the list in README.md
python3 update.py --check   only report dead or archived entries
"""

import argparse
import http.client
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET

START = "<!-- list:start -->"
END = "<!-- list:end -->"
UA = "awesome-turkish-llm-update"


def get(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            if exc.code in (404, 410) or attempt == 2:
                raise
            if exc.code == 429:
                wait = exc.headers.get("Retry-After", "")
                time.sleep(min(int(wait), 120) if wait.isdigit() else 20 * (attempt + 1))
                continue
        except (OSError, http.client.HTTPException):
            if attempt == 2:
                raise
        time.sleep(2 * (attempt + 1))


def hugging_face(url):
    m = re.match(r"https://huggingface\.co/(?:(datasets|spaces)/)?([^/]+/[^/]+)$", url)
    kind = {"datasets": "datasets", "spaces": "spaces"}.get(m.group(1), "models")
    data = json.loads(get("https://huggingface.co/api/%s/%s" % (kind, m.group(2))))
    license = (data.get("cardData") or {}).get("license")
    if not license:
        tags = [t[8:] for t in data.get("tags", []) if t.startswith("license:")]
        license = tags[0] if tags else None
    if isinstance(license, list):
        license = license[0]
    return {"name": m.group(2), "license": license, "updated": data.get("lastModified")}


def github(url):
    repo = url.split("github.com/")[1].strip("/")
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    data = json.loads(get("https://api.github.com/repos/" + repo, headers))
    spdx = (data.get("license") or {}).get("spdx_id")
    if spdx == "NOASSERTION":
        spdx = "see repo"
    return {"name": data["full_name"], "license": spdx, "updated": data.get("pushed_at"),
            "archived": data.get("archived")}


def arxiv(url):
    paper = url.rsplit("/", 1)[1]
    root = ET.fromstring(get("http://export.arxiv.org/api/query?id_list=" + paper))
    ns = {"a": "http://www.w3.org/2005/Atom"}
    entry = root.find("a:entry", ns)
    title = entry.find("a:title", ns)
    if title is None:
        raise LookupError("no such paper")
    return {"name": " ".join(title.text.split()), "updated": entry.find("a:published", ns).text}


def lookup(url):
    if "huggingface.co" in url:
        return hugging_face(url)
    if "github.com" in url:
        return github(url)
    if "arxiv.org" in url:
        return arxiv(url)
    raise ValueError("unknown host: " + url)


def cell(text):
    return (text or "").replace("|", "\\|")


def render(sections, info):
    out = []
    for section in sections:
        out.append("## " + section["section"])
        out.append("")
        papers = section["section"] == "Papers"
        out.append("| Title | Date |" if papers else "| Name | What it is | License | Updated |")
        out.append("|---|---|" if papers else "|---|---|---|---|")
        for url, note in section["items"]:
            meta = info[url]
            month = (meta.get("updated") or "")[:7]
            link = "[%s](%s)" % (cell(meta["name"]), url)
            if papers:
                out.append("| %s | %s |" % (link, month))
            else:
                out.append("| %s | %s | %s | %s |" % (link, cell(note), cell(meta.get("license")) or "-", month))
        out.append("")
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="report problems without touching README.md")
    args = ap.parse_args(argv)

    with open("entries.json", encoding="utf-8") as f:
        sections = json.load(f)

    info, problems = {}, []
    for section in sections:
        for url, _ in section["items"]:
            try:
                info[url] = lookup(url)
                if info[url].get("archived"):
                    problems.append("%s: archived" % url)
            except Exception as exc:
                problems.append("%s: %s" % (url, exc))
            # arXiv asks for about three seconds between API calls
            time.sleep(3 if "arxiv.org" in url else 0.3)

    for p in problems:
        print(p, file=sys.stderr)
    if args.check or problems:
        return 1 if problems else 0

    with open("README.md", encoding="utf-8") as f:
        readme = f.read()
    head, rest = readme.split(START, 1)
    tail = rest.split(END, 1)[1]
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(head + START + "\n" + render(sections, info) + END + tail)
    print("%d entries" % len(info))
    return 0


if __name__ == "__main__":
    sys.exit(main())
