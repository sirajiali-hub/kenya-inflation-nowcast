"""Download every KNBS monthly CPI report (Jan 2007 to today) into data/knbs_reports.

How it finds them:
1. Reads the KNBS release posts (one per month) and takes the PDF link from each.
2. For any month still missing, tries the KNBS download page names and usual file names.
3. Saves each report as YYYY-MM.pdf and prints which months are still missing.
Uses only built in Python, nothing to install. Safe to run again: it skips files it already has.
"""
import json, re, time, urllib.request, urllib.parse
from pathlib import Path

OUT = Path.home() / "OneDrive" / "Desktop" / "Data-science" / "kenya-inflation-nowcast" / "data" / "knbs_reports"
OUT.mkdir(parents=True, exist_ok=True)
START = (2007, 1)  # change to (2019, 2) for the current basket only
MONTHS = ["january", "february", "march", "april", "may", "june", "july",
          "august", "september", "october", "november", "december"]
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) research script"}


def get(url, timeout=60):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def month_of(name):
    """Find 'September-2022' style month and year in a file name or title."""
    s = name.lower()
    m = re.search(r"(" + "|".join(MONTHS) + r")[\s_\-,]*(20\d\d)", s)
    if m:
        return int(m.group(2)), MONTHS.index(m.group(1)) + 1
    m = re.search(r"\b(" + "|".join(x[:3] for x in MONTHS) + r")[a-z]*[\s_\-,]*(20\d\d)", s)
    if m:
        return int(m.group(2)), [x[:3] for x in MONTHS].index(m.group(1)) + 1
    return None


def is_cpi(name):
    s = name.lower()
    return ("consumer" in s and "price" in s) or "cpi" in s or "inflation" in s


# Step 1: the KNBS news posts, one per monthly release, each with its PDF link inside
found = {}  # (year, month) -> list of urls
POST_SEARCHES = ["consumer price indices", "inflation rates", "CPI"]
PDF_RE = re.compile(r'href=["\']([^"\']+?\.pdf|[^"\']*/download/[^"\']+)["\']', re.I)
for term in POST_SEARCHES:
    for page in range(1, 40):
        q = urllib.parse.urlencode({"search": term, "per_page": 100, "page": page,
                                    "_fields": "title,link,content"})
        try:
            items = json.loads(get(f"https://www.knbs.or.ke/wp-json/wp/v2/posts?{q}"))
        except Exception:
            break
        if not isinstance(items, list) or not items:
            break
        for it in items:
            title = (it.get("title") or {}).get("rendered", "")
            html = (it.get("content") or {}).get("rendered", "")
            ym = month_of(title) or month_of(it.get("link", ""))
            if not ym or ym < START or not is_cpi(title + " " + it.get("link", "")):
                continue
            pdfs = PDF_RE.findall(html)
            if not pdfs:  # the post's download page uses the same name as the post
                slug = it.get("link", "").rstrip("/").rsplit("/", 1)[-1]
                pdfs = [f"https://www.knbs.or.ke/download/{slug}/"] if slug else []
            for url in pdfs:
                url = url.replace("\\/", "/").split("#")[0]
                if is_cpi(url) or month_of(url) == ym:
                    found.setdefault(ym, [])
                    if url not in found[ym]:
                        found[ym].append(url)
        time.sleep(0.5)
print(f"Step 1: the KNBS release posts gave reports for {len(found)} months", flush=True)

# Step 2: download. For each month try the links found, then KNBS download page names.
today = time.localtime()
all_months = [(y, m) for y in range(START[0], today.tm_year + 1) for m in range(1, 13)
              if (y, m) >= START and (y, m) < (today.tm_year, today.tm_mon)]


def save(url, dest):
    try:
        data = get(url, timeout=120)
    except Exception:
        return False
    if data[:4] == b"%PDF":
        dest.write_bytes(data)
        return True
    return False


def slug_guesses(y, m):
    mn = MONTHS[m - 1]
    base = "https://www.knbs.or.ke/download/"
    return [f"{base}consumer-price-indices-and-inflation-rates-for-{mn}-{y}/",
            f"{base}consumer-price-indices-and-inflation-rates-{mn}-{y}/",
            f"{base}kenya-consumer-price-indices-and-inflation-rates-{mn}-{y}/",
            f"{base}cpi-and-inflation-rates-for-{mn}-{y}/"]


def file_guesses(y, m):
    mname = MONTHS[m - 1].capitalize()
    names = [f"Kenya-Consumer-Price-Indices-and-Inflation-Rates-{mname}-{y}.pdf",
             f"Kenya-Consumer-Price-Indices-and-Inflation-Rates-{mname}-{y}_1.pdf",
             f"{mname}-{y}-CPI-.pdf", f"{mname}-{y}-CPI.pdf"]
    folders = [(y, m), (y + (m == 12), m % 12 + 1)]
    return [f"https://www.knbs.or.ke/wp-content/uploads/{fy}/{fm:02d}/{n}"
            for fy, fm in folders for n in names]


got, missing = 0, []
for i, (y, m) in enumerate(all_months, 1):
    dest = OUT / f"{y}-{m:02d}.pdf"
    if dest.exists() and dest.stat().st_size > 50_000:
        got += 1
        continue
    urls = sorted(found.get((y, m), []), key=lambda u: "highlight" in u.lower())
    ok = any(save(u, dest) for u in urls + slug_guesses(y, m) + file_guesses(y, m))
    if ok:
        got += 1
    else:
        missing.append(f"{y}-{m:02d}")
    if i % 12 == 0:
        print(f"  checked to {y}-{m:02d}: {got} saved so far", flush=True)
    time.sleep(0.3)

print(f"Saved {got} of {len(all_months)} monthly reports in {OUT}")
print("Missing months:", ", ".join(missing) if missing else "none")
