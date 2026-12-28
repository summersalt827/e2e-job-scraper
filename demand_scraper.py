#!/usr/bin/env python3
"""Demand scraper: n8n forum + GitHub issues -> structured lead list. Run daily."""
import json, subprocess, datetime, urllib.request, re, html, sys

OUT = f"leads_{datetime.date.today().isoformat()}.md"
KW = re.compile(
    r"help|looking for|how (do|to|can)|anyone|stuck|recommend|which tool|error|"
    r"automate|automation|workflow|paid|hire|freelancer|quote",
    re.I,
)

def fetch_forum():
    req = urllib.request.Request(
        "https://community.n8n.io/latest.json",
        headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"},
    )
    data = json.load(urllib.request.urlopen(req, timeout=20))
    users = {u["id"]: u["username"] for u in data["users"]}
    leads = []
    for t in data["topic_list"]["topics"][:60]:
        title = html.unescape(t["title"])
        if KW.search(title):
            op_id = (t.get("posters") or [{}])[0].get("user_id")
            leads.append({
                "source": "n8n-forum",
                "title": title,
                "url": f"https://community.n8n.io/t/{t['slug']}/{t['id']}",
                "author": users.get(op_id, ""),
                "date": (t.get("created_at") or "")[:10],
                "channel": "forum 回帖/私信",
            })
    return leads

def gh(*args):
    r = subprocess.run(["gh", "api", *args], capture_output=True, text=True, timeout=30)
    return json.loads(r.stdout) if r.returncode == 0 else None

def fetch_github_issues():
    leads = []
    for q in ["automation help", "n8n looking for", "ai agent looking for"]:
        d = gh("search/issues", "-f", f"q={q} created:>2026-12-01", "-f", "per_page=10")
        if not d:
            continue
        for it in d.get("items", []):
            title = it.get("title") or ""
            if not KW.search(title):
                continue
            leads.append({
                "source": "github-issue",
                "title": title,
                "url": it.get("html_url") or "",
                "author": (it.get("user") or {}).get("login") or "",
                "date": (it.get("created_at") or "")[:10],
                "channel": "issue 回复/GitHub 主页找邮箱",
            })
    return leads

def main():
    leads = fetch_forum() + fetch_github_issues()
    seen, dedup = set(), []
    for l in leads:
        if l["url"] in seen:
            continue
        seen.add(l["url"])
        dedup.append(l)
    lines = [f"# Demand leads {datetime.date.today()} ({len(dedup)} 条)", ""]
    for l in dedup[:15]:
        lines += [
            f"- **[{l['title']}]({l['url']})**",
            f"  - 源: {l['source']} | 作者: {l['author']} | 日期: {l['date']}",
            f"  - 触达: {l['channel']}",
        ]
    open(OUT, "w").write("\n".join(lines))
    print(f"Wrote {len(dedup)} leads -> {OUT}")
    for l in dedup[:15]:
        print(f"[{l['source']}] {l['title'][:70]} | @{l['author']}")

if __name__ == "__main__":
    main()
