#!/usr/bin/env python3
"""校验偏好卡：必填字段齐全、确定度合法、无疑似密钥。用法: lint_cards.py <目录>"""
import re, sys, pathlib
REQ_FM = ["id", "规则", "确定度", "来源"]
REQ_BODY = ["用户原话", "错误做法", "正确做法", "适用", "不适用"]
SECRET = re.compile(r"(sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
def check(p):
    t = p.read_text(encoding="utf-8"); errs = []
    m = re.match(r"---\n(.*?)\n---\n(.*)", t, re.S)
    if not m: return ["缺少 front matter"]
    fm, body = m.group(1), m.group(2)
    for k in REQ_FM:
        if not re.search(rf"^{k}:\s*\S", fm, re.M): errs.append(f"缺字段 {k}")
    c = re.search(r"^确定度:\s*(\S+)", fm, re.M)
    if c and c.group(1) not in ("明确", "推断"): errs.append("确定度须为 明确/推断")
    for k in REQ_BODY:
        if not re.search(rf"\*\*{k}\*\*：\s*\S", body): errs.append(f"缺段落 {k}")
    if SECRET.search(t): errs.append("疑似密钥")
    return errs
def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    bad = 0
    for p in sorted(root.rglob("*.md")):
        if p.name in ("INDEX.md", "approvals.md", "preference-card.md") or not p.read_text(encoding="utf-8").startswith("---"): continue
        e = check(p)
        if e: bad += 1; print(f"✗ {p}: " + "；".join(e))
        else: print(f"✓ {p}")
    sys.exit(1 if bad else 0)
if __name__ == "__main__": main()
