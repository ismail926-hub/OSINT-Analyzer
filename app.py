# pip install flask

import os
import re
import ssl
from html import unescape
from urllib.parse import quote_plus
from urllib.request import Request, urlopen

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/123.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}


def classify_site(link, title):
    link_lower = link.lower() if link else ""
    title_lower = title.lower() if title else ""

    social_sites = {
        "Facebook": ["facebook.com", "facebook", "fb"],
        "YouTube": ["youtube.com", "youtube", "youtu.be"],
        "Telegram": ["telegram.org", "t.me", "telegram"],
        "GitHub": ["github.com", "github"],
        "LinkedIn": ["linkedin.com", "linkedin"],
        "Reddit": ["reddit.com", "reddit"],
        "TikTok": ["tiktok.com", "tiktok"],
        "Instagram": ["instagram.com", "instagram"],
        "X": ["twitter.com", "x.com", "twitter"],
    }
    for site, keywords in social_sites.items():
        if any(k in link_lower or k in title_lower for k in keywords):
            return site

    education_sites = {
        "Udemy": ["udemy.com", "udemy"],
        "Coursera": ["coursera.org", "coursera"],
    }
    for site, keywords in education_sites.items():
        if any(k in link_lower or k in title_lower for k in keywords):
            return site

    news_sites = ["cnn.com", "bbc.com", "aljazeera.com"]
    if any(k in link_lower or k in title_lower for k in news_sites):
        return "News Site"

    if any(word in title_lower for word in ["@", "mail", "email"]):
        return "Emails"

    if any(word in title_lower for word in ["phone", "mobile", "tel", "whatsapp"]):
        return "Phone Numbers"

    if any(word in title_lower for word in [".edu", ".org", "gov", "site", "website"]):
        return "Official Sites"

    return "Website"


def strip_tags(value):
    clean = re.sub(r"<[^>]+>", " ", value or "")
    clean = unescape(clean)
    return re.sub(r"\s+", " ", clean).strip()


def fetch_html(url):
    request_obj = Request(url, headers=DEFAULT_HEADERS)
    ssl_context = ssl.create_default_context()
    with urlopen(request_obj, timeout=20, context=ssl_context) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(charset, errors="ignore")


def parse_duckduckgo_results(html):
    results = []
    patterns = [
        re.compile(
            r'<a[^>]+class="[^"]*result-link[^"]*"[^>]+href="(?P<link>[^"]+)"[^>]*>(?P<title>.*?)</a>',
            re.IGNORECASE | re.DOTALL,
        ),
        re.compile(
            r'<a[^>]+class="[^"]*result__a[^"]*"[^>]+href="(?P<link>[^"]+)"[^>]*>(?P<title>.*?)</a>',
            re.IGNORECASE | re.DOTALL,
        ),
        re.compile(
            r'<a[^>]+rel="nofollow"[^>]+href="(?P<link>[^"]+)"[^>]*>(?P<title>.*?)</a>',
            re.IGNORECASE | re.DOTALL,
        ),
    ]

    for pattern in patterns:
        for match in pattern.finditer(html):
            link = unescape(match.group("link")).strip()
            title = strip_tags(match.group("title"))
            if not link or not title:
                continue
            results.append(
                {
                    "title": title,
                    "link": link,
                    "image": None,
                    "type": classify_site(link, title),
                }
            )

        if results:
            break

    return dedupe_results(results)


def parse_startpage_results(html):
    results = []
    blocks = re.findall(
        r'<a[^>]+href="(?P<link>https?://[^"]+)"[^>]*class="[^"]*w-gl__result-title[^"]*"[^>]*>(?P<title>.*?)</a>',
        html,
        re.IGNORECASE | re.DOTALL,
    )

    for link, title in blocks:
        clean_link = unescape(link).strip()
        clean_title = strip_tags(title)
        if not clean_link or not clean_title:
            continue
        results.append(
            {
                "title": clean_title,
                "link": clean_link,
                "image": None,
                "type": classify_site(clean_link, clean_title),
            }
        )
    return results


def parse_bing_results(html):
    results = []
    blocks = re.findall(
        r'<li class="b_algo".*?</li>',
        html,
        re.IGNORECASE | re.DOTALL,
    )

    for block in blocks:
        link_match = re.search(
            r'<h2>\s*<a[^>]+href="(?P<link>[^"]+)"[^>]*>(?P<title>.*?)</a>',
            block,
            re.IGNORECASE | re.DOTALL,
        )
        if not link_match:
            continue

        link = unescape(link_match.group("link")).strip()
        title = strip_tags(link_match.group("title"))
        if not link or not title:
            continue

        results.append(
            {
                "title": title,
                "link": link,
                "image": None,
                "type": classify_site(link, title),
            }
        )
    return results


def dedupe_results(results):
    unique_results = []
    seen_links = set()

    for item in results:
        link = item.get("link", "").strip()
        if not link or link in seen_links:
            continue
        seen_links.add(link)
        unique_results.append(item)

    return unique_results


def search_duckduckgo(query, depth):
    collected = []
    for page_number in range(depth):
        offset = page_number * 30
        url = f"https://html.duckduckgo.com/html/?q={quote_plus(query)}&s={offset}"
        html = fetch_html(url)
        collected.extend(parse_duckduckgo_results(html))
    return dedupe_results(collected)


def search_bing(query, depth):
    collected = []
    for page_number in range(depth):
        first = page_number * 10 + 1
        url = f"https://www.bing.com/search?q={quote_plus(query)}&first={first}"
        html = fetch_html(url)
        collected.extend(parse_bing_results(html))
    return dedupe_results(collected)


def search_startpage(query, depth):
    collected = []
    for page_number in range(depth):
        offset = page_number * 10
        url = f"https://www.startpage.com/sp/search?query={quote_plus(query)}&page={page_number + 1}&cat=web"
        html = fetch_html(url)
        collected.extend(parse_startpage_results(html))
        if len(collected) >= (offset + 10):
            continue
    return dedupe_results(collected)


def osint_ex(query, depth=2):
    if not query:
        return []

    try:
        pages_to_fetch = max(1, min(int(depth), 5))
    except (TypeError, ValueError):
        pages_to_fetch = 2

    search_errors = []

    for search_func in (search_duckduckgo, search_bing, search_startpage):
        try:
            results = search_func(query, pages_to_fetch)
            if results:
                return {
                    "results": results,
                    "error": None,
                    "source": search_func.__name__,
                }
        except Exception as exc:
            search_errors.append(f"{search_func.__name__}: {exc}")

    error_message = " | ".join(search_errors) if search_errors else "No results returned from providers"
    print("Search failed:", error_message)
    return {
        "results": [],
        "error": error_message,
        "source": None,
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/search", methods=["POST"])
def search():
    query = request.form.get("query", "").strip()
    depth = request.form.get("depth", 2)
    payload = osint_ex(query, depth)
    return jsonify(payload)


if __name__ == "__main__":
    host = os.environ.get("FLASK_HOST", "0.0.0.0")
    port = int(os.environ.get("FLASK_PORT", "5000"))
    app.run(host=host, port=port, debug=False, use_reloader=False)
