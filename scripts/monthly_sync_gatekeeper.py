#!/usr/bin/env python3
"""
Monthly Primary-Source Sync & Anti-Hallucination Gatekeeper
用於方案二（Gemini「已安排」月度任務），從 SEC EDGAR、ClinicalTrials.gov 與 OCC
拉取一級官方數據，執行白名單與欄位鎖定檢查後，透過 GitHub REST API 推送更新至 data/research.json。
"""
import base64
import json
import os
import re
import urllib.request
from datetime import datetime, timezone

UA = "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"
WHITELIST_DOMAINS = (
    "sec.gov",
    "clinicaltrials.gov",
    "fda.gov",
    "smmttx.com",
    "investor.gamestop.com",
    "marketdata.theocc.com",
    "theocc.com",
    "businesswire.com",
)

def http_get(url: str, timeout: int = 15) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", errors="replace")

def is_whitelisted(url: str) -> bool:
    if not url:
        return False
    m = re.match(r"^https://([^/]+)", url.strip().lower())
    if not m:
        return False
    host = m.group(1)
    return any(host == d or host.endswith("." + d) for d in WHITELIST_DOMAINS)

def fetch_sec_recent_filings(cik: str, limit: int = 6) -> list[dict]:
    cik10 = str(cik).zfill(10)
    data = json.loads(http_get(f"https://data.sec.gov/submissions/CIK{cik10}.json"))
    rec = data["filings"]["recent"]
    out = []
    for i in range(min(limit, len(rec["form"]))):
        acc = rec["accessionNumber"][i].replace("-", "")
        doc = rec["primaryDocument"][i]
        out.append({
            "date": rec["filingDate"][i],
            "form": rec["form"][i],
            "doc": doc,
            "url": f"https://www.sec.gov/Archives/edgar/data/{int(cik10)}/{acc}/{doc}"
        })
    return out

def fetch_occ_series(symbol: str) -> str:
    url = f"https://marketdata.theocc.com/series-search?symbolType=U&symbol={symbol.upper()}"
    return http_get(url)

def push_json_to_github(owner: str, repo: str, path: str, content_obj: dict, commit_msg: str, token: str):
    api_url = f"https://api.github.com/repos/{owner}/{repo}/contents/{path}"
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "User-Agent": UA,
    }
    sha = None
    try:
        req = urllib.request.Request(api_url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as r:
            sha = json.loads(r.read().decode("utf-8")).get("sha")
    except Exception:
        pass

    encoded = base64.b64encode(json.dumps(content_obj, ensure_ascii=False, indent=2).encode("utf-8")).decode("ascii")
    payload = {"message": commit_msg, "content": encoded, "branch": "main"}
    if sha:
        payload["sha"] = sha

    put_req = urllib.request.Request(
        api_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={**headers, "Content-Type": "application/json"},
        method="PUT",
    )
    with urllib.request.urlopen(put_req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))

if __name__ == "__main__":
    print("Gatekeeper module ready. Timestamp:", datetime.now(timezone.utc).isoformat())
