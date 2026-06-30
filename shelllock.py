#!/usr/bin/env python3
# ============================================================
#   ShelLock OSINT Tool v1.0
#   by Shellock / obunny
#   Usage: sherlock <platform> <@username>
# ============================================================

import sys
import os
import re
import json
import time
import datetime
import urllib.parse
import threading
import hashlib
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TimeElapsedColumn
from rich.text import Text
from rich.rule import Rule
from rich.columns import Columns
from rich import box
from colorama import init, Fore, Style

init(autoreset=True)
console = Console(highlight=False)

# ─────────────────────────────────────────────
#  ASCII ART BANNER
# ─────────────────────────────────────────────

BANNER = r"""
 ███████╗██╗  ██╗███████╗██╗     ██╗      ██████╗  ██████╗██╗  ██╗
 ██╔════╝██║  ██║██╔════╝██║     ██║     ██╔═══██╗██╔════╝██║ ██╔╝
 ███████╗███████║█████╗  ██║     ██║     ██║   ██║██║     █████╔╝ 
 ╚════██║██╔══██║██╔══╝  ██║     ██║     ██║   ██║██║     ██╔═██╗ 
 ███████║██║  ██║███████╗███████╗███████╗╚██████╔╝╚██████╗██║  ██╗
 ╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝╚══════╝ ╚═════╝  ╚═════╝╚═╝  ╚═╝
"""

SUBTITLE = "  ⚡  OSINT Intelligence Engine  |  Social Media Profiler  |  v1.0  ⚡"
DIVIDER  = "  ─────────────────────────────────────────────────────────────────────"

SUPPORTED = ["instagram","tiktok","youtube","kwai","twitter","x","facebook","twitch","reddit","github","pinterest","snapchat","telegram","linkedin"]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
}

SHERLOCK_SITES = {
    "Twitter/X":       "https://twitter.com/{}",
    "Instagram":       "https://www.instagram.com/{}/",
    "TikTok":          "https://www.tiktok.com/@{}",
    "YouTube":         "https://www.youtube.com/@{}",
    "GitHub":          "https://github.com/{}",
    "Reddit":          "https://www.reddit.com/user/{}",
    "Pinterest":       "https://www.pinterest.com/{}/",
    "Twitch":          "https://www.twitch.tv/{}",
    "Facebook":        "https://www.facebook.com/{}",
    "Snapchat":        "https://www.snapchat.com/add/{}",
    "Telegram":        "https://t.me/{}",
    "LinkedIn":        "https://www.linkedin.com/in/{}/",
    "SoundCloud":      "https://soundcloud.com/{}",
    "Spotify":         "https://open.spotify.com/user/{}",
    "Steam":           "https://steamcommunity.com/id/{}",
    "Tumblr":          "https://www.tumblr.com/{}",
    "Vimeo":           "https://vimeo.com/{}",
    "DeviantArt":      "https://www.deviantart.com/{}",
    "Medium":          "https://medium.com/@{}",
    "Flickr":          "https://www.flickr.com/people/{}",
    "Behance":         "https://www.behance.net/{}",
    "Dribbble":        "https://dribbble.com/{}",
    "ProductHunt":     "https://www.producthunt.com/@{}",
    "Patreon":         "https://www.patreon.com/{}",
    "Quora":           "https://www.quora.com/profile/{}",
    "HackerNews":      "https://news.ycombinator.com/user?id={}",
    "StackOverflow":   "https://stackoverflow.com/users/{}",
    "AboutMe":         "https://about.me/{}",
    "Keybase":         "https://keybase.io/{}",
    "VK":              "https://vk.com/{}",
    "OK.ru":           "https://ok.ru/{}",
    "Rumble":          "https://rumble.com/user/{}",
    "Kwai":            "https://www.kwai.com/@{}",
    "Kick":            "https://kick.com/{}",
    "Dailymotion":     "https://www.dailymotion.com/{}",
    "Mixcloud":        "https://www.mixcloud.com/{}/",
    "Last.fm":         "https://www.last.fm/user/{}",
    "Goodreads":       "https://www.goodreads.com/{}",
    "Codecademy":      "https://www.codecademy.com/profiles/{}",
    "Kongregate":      "https://www.kongregate.com/accounts/{}",
    "Ask.fm":          "https://ask.fm/{}",
    "Fiverr":          "https://www.fiverr.com/{}",
    "Upwork":          "https://www.upwork.com/freelancers/~{}",
    "BuyMeACoffee":    "https://buymeacoffee.com/{}",
    "Ko-fi":           "https://ko-fi.com/{}",
    "Linktree":        "https://linktr.ee/{}",
    "Carrd":           "https://{}.carrd.co",
    "Substack":        "https://{}.substack.com",
    "GitLab":          "https://gitlab.com/{}",
    "Bitbucket":       "https://bitbucket.org/{}",
    "Roblox":          "https://www.roblox.com/user.aspx?username={}",
    "Minecraft":       "https://namemc.com/profile/{}",
    "Chess.com":       "https://www.chess.com/member/{}",
    "Letterboxd":      "https://letterboxd.com/{}",
    "Strava":          "https://www.strava.com/athletes/{}",
    "Replit":          "https://replit.com/@{}",
}


# ─────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────

def clean_username(username: str) -> str:
    return username.lstrip("@").strip()

def safe_get(url, timeout=10, session=None):
    try:
        s = session or requests.Session()
        r = s.get(url, headers=HEADERS, timeout=timeout, allow_redirects=True)
        return r
    except Exception:
        return None

def print_banner():
    os.system("cls" if os.name == "nt" else "clear")
    for line in BANNER.split("\n"):
        console.print(f"[bold red]{line}[/bold red]")
    console.print(f"[red]{SUBTITLE}[/red]")
    console.print(f"[dim red]{DIVIDER}[/dim red]")
    console.print()
    console.print("[dim]  Developed by [bold red]Shellock[/bold red] | OSINT Intelligence | Use Responsibly[/dim]")
    console.print()

def section(title):
    console.print()
    console.rule(f"[bold red]  {title}  [/bold red]", style="red")
    console.print()


# ─────────────────────────────────────────────
#  PLATFORM SCRAPERS
# ─────────────────────────────────────────────

def scrape_youtube(username):
    data = {}
    u = clean_username(username)
    urls_to_try = [
        f"https://www.youtube.com/@{u}",
        f"https://www.youtube.com/c/{u}",
        f"https://www.youtube.com/user/{u}",
    ]
    session = requests.Session()
    r = None
    for url in urls_to_try:
        r = safe_get(url, session=session)
        if r and r.status_code == 200 and "yt-page-data" not in r.text:
            data["profile_url"] = url
            break
    if not r:
        return data
    html = r.text
    data["platform"] = "YouTube"
    data["username"] = u
    # extract metadata via og tags
    soup = BeautifulSoup(html, "html.parser")
    def og(prop):
        tag = soup.find("meta", property=prop) or soup.find("meta", attrs={"name": prop})
        return tag["content"] if tag and tag.get("content") else None
    data["display_name"] = og("og:title") or og("twitter:title") or u
    data["description"] = og("og:description") or og("twitter:description") or ""
    data["avatar_url"] = og("og:image") or ""
    # try to grab channel id from source
    cid = re.search(r'"channelId":"(UC[^"]+)"', html)
    data["channel_id"] = cid.group(1) if cid else ""
    # subscriber count
    subs = re.search(r'"subscriberCountText":\{"simpleText":"([^"]+)"', html)
    if not subs:
        subs = re.search(r'subscribers[" >]+([0-9.,KMB]+)', html, re.IGNORECASE)
    data["subscribers"] = subs.group(1) if subs else "?"
    # video count
    vids = re.search(r'"videoCountText":\{"runs":\[.*?"text":"([^"]+)"', html)
    data["video_count"] = vids.group(1) if vids else "?"
    # links in about
    links = re.findall(r'https?://[^\s"<>]+', html)
    ext_links = list(set([l for l in links if "youtube.com" not in l and "google.com" not in l and "gstatic" not in l]))[:10]
    data["external_links"] = ext_links
    return data


def scrape_instagram(username):
    data = {}
    u = clean_username(username)
    url = f"https://www.instagram.com/{u}/"
    data["platform"] = "Instagram"
    data["username"] = u
    data["profile_url"] = url
    r = safe_get(f"https://i.instagram.com/api/v1/users/web_profile_info/?username={u}",
                 session=requests.Session())
    if r and r.status_code == 200:
        try:
            j = r.json()
            user = j["data"]["user"]
            data["display_name"] = user.get("full_name", u)
            data["bio"] = user.get("biography", "")
            data["followers"] = user.get("edge_followed_by", {}).get("count", "?")
            data["following"] = user.get("edge_follow", {}).get("count", "?")
            data["posts"] = user.get("edge_owner_to_timeline_media", {}).get("count", "?")
            data["is_private"] = user.get("is_private", False)
            data["is_verified"] = user.get("is_verified", False)
            data["avatar_url"] = user.get("profile_pic_url_hd") or user.get("profile_pic_url", "")
            data["external_url"] = user.get("external_url", "")
            data["category"] = user.get("category_name", "")
        except Exception:
            pass
    if not data.get("display_name"):
        r2 = safe_get(url)
        if r2:
            soup = BeautifulSoup(r2.text, "html.parser")
            def og(p): 
                t = soup.find("meta", property=p)
                return t["content"] if t else None
            data["display_name"] = og("og:title") or u
            data["description"] = og("og:description") or ""
            data["avatar_url"] = og("og:image") or ""
    return data


def scrape_tiktok(username):
    data = {}
    u = clean_username(username)
    url = f"https://www.tiktok.com/@{u}"
    data["platform"] = "TikTok"
    data["username"] = u
    data["profile_url"] = url
    r = safe_get(url)
    if not r:
        return data
    soup = BeautifulSoup(r.text, "html.parser")
    def og(p):
        t = soup.find("meta", property=p) or soup.find("meta", attrs={"name": p})
        return t["content"] if t and t.get("content") else None
    data["display_name"] = og("og:title") or u
    data["description"] = og("og:description") or ""
    data["avatar_url"] = og("og:image") or ""
    # try JSON-LD
    scripts = soup.find_all("script", type="application/json")
    for sc in scripts:
        try:
            j = json.loads(sc.string)
            txt = json.dumps(j)
            fans = re.search(r'"followerCount":(\d+)', txt)
            likes = re.search(r'"heartCount":(\d+)', txt)
            vids = re.search(r'"videoCount":(\d+)', txt)
            if fans:
                data["followers"] = fans.group(1)
            if likes:
                data["likes"] = likes.group(1)
            if vids:
                data["videos"] = vids.group(1)
        except Exception:
            pass
    return data


def scrape_kwai(username):
    data = {}
    u = clean_username(username)
    url = f"https://www.kwai.com/@{u}"
    data["platform"] = "Kwai"
    data["username"] = u
    data["profile_url"] = url
    r = safe_get(url)
    if not r:
        return data
    soup = BeautifulSoup(r.text, "html.parser")
    def og(p):
        t = soup.find("meta", property=p) or soup.find("meta", attrs={"name": p})
        return t["content"] if t and t.get("content") else None
    data["display_name"] = og("og:title") or u
    data["description"] = og("og:description") or ""
    data["avatar_url"] = og("og:image") or ""
    return data


def scrape_profile(platform, username):
    p = platform.lower()
    if p == "youtube":
        return scrape_youtube(username)
    elif p == "instagram":
        return scrape_instagram(username)
    elif p == "tiktok":
        return scrape_tiktok(username)
    elif p == "kwai":
        return scrape_kwai(username)
    else:
        # generic og scrape
        u = clean_username(username)
        url = f"https://www.{p}.com/{u}"
        data = {"platform": p.capitalize(), "username": u, "profile_url": url}
        r = safe_get(url)
        if r:
            soup = BeautifulSoup(r.text, "html.parser")
            def og(prop):
                t = soup.find("meta", property=prop) or soup.find("meta", attrs={"name": prop})
                return t["content"] if t and t.get("content") else None
            data["display_name"] = og("og:title") or u
            data["description"] = og("og:description") or ""
            data["avatar_url"] = og("og:image") or ""
        return data


# ─────────────────────────────────────────────
#  OSINT: USERNAME CROSSCHECK ON 60+ SITES
# ─────────────────────────────────────────────

def check_username_sites(username):
    u = clean_username(username)
    found = []
    not_found = []
    errors = []

    def check(site_name, url_template):
        url = url_template.format(u)
        try:
            r = requests.get(url, headers=HEADERS, timeout=8, allow_redirects=True)
            if r.status_code == 200 and len(r.text) > 500:
                found.append((site_name, url))
            else:
                not_found.append(site_name)
        except Exception:
            errors.append(site_name)

    threads = []
    for site_name, url_tpl in SHERLOCK_SITES.items():
        t = threading.Thread(target=check, args=(site_name, url_tpl), daemon=True)
        threads.append(t)
        t.start()
    for t in threads:
        t.join(timeout=12)
    return found, not_found, errors


# ─────────────────────────────────────────────
#  OSINT: GOOGLE SEARCH (DORK)
# ─────────────────────────────────────────────

def google_dork(query, num=10):
    results = []
    url = f"https://www.google.com/search?q={urllib.parse.quote(query)}&num={num}"
    r = safe_get(url)
    if not r:
        return results
    soup = BeautifulSoup(r.text, "html.parser")
    for g in soup.select("div.g"):
        a = g.find("a")
        title_el = g.find("h3")
        snippet_el = g.find("div", class_=re.compile(r"VwiC3b|s3v9rd|st"))
        if a and a.get("href") and title_el:
            results.append({
                "title": title_el.get_text(),
                "url": a["href"],
                "snippet": snippet_el.get_text() if snippet_el else ""
            })
    return results[:num]


def bing_search(query, num=10):
    results = []
    url = f"https://www.bing.com/search?q={urllib.parse.quote(query)}&count={num}"
    r = safe_get(url)
    if not r:
        return results
    soup = BeautifulSoup(r.text, "html.parser")
    for li in soup.select("li.b_algo"):
        a = li.find("a")
        p = li.find("p") or li.find("div", class_="b_caption")
        if a and a.get("href"):
            results.append({
                "title": a.get_text(),
                "url": a["href"],
                "snippet": p.get_text() if p else ""
            })
    return results[:num]


# ─────────────────────────────────────────────
#  OSINT: REVERSE IMAGE SEARCH
# ─────────────────────────────────────────────

def reverse_image_search(image_url):
    results = {}
    if not image_url:
        return results
    # Google Lens
    gl_url = f"https://lens.google.com/uploadbyurl?url={urllib.parse.quote(image_url)}"
    results["google_lens"] = gl_url
    # TinEye
    te_url = f"https://tineye.com/search?url={urllib.parse.quote(image_url)}"
    results["tineye"] = te_url
    # Yandex
    ya_url = f"https://yandex.com/images/search?url={urllib.parse.quote(image_url)}&rpt=imageview"
    results["yandex"] = ya_url
    # Bing Visual Search
    bing_url = f"https://www.bing.com/images/search?view=detailv2&iss=sbi&q=imgurl:{urllib.parse.quote(image_url)}"
    results["bing_visual"] = bing_url
    return results


# ─────────────────────────────────────────────
#  EXTRACT REAL NAME / EMAIL / LINKS FROM BIO
# ─────────────────────────────────────────────

def extract_entities(text):
    entities = {}
    if not text:
        return entities
    # Email
    emails = re.findall(r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}", text)
    if emails:
        entities["emails"] = list(set(emails))
    # Phone
    phones = re.findall(r"[\+]?[(\s]?[0-9]{1,4}[)\s]?[-\s]?[0-9]{2,4}[-\s]?[0-9]{3,4}[-\s]?[0-9]{3,4}", text)
    if phones:
        entities["phones"] = [p.strip() for p in phones[:5]]
    # URLs
    urls = re.findall(r"https?://[^\s\|<>\"']+", text)
    if urls:
        entities["urls"] = list(set(urls[:10]))
    # Possible real name (Capitalized words)
    name_match = re.findall(r"\b[A-Z][a-z]{2,}\s[A-Z][a-z]{2,}(?:\s[A-Z][a-z]{2,})?\b", text)
    if name_match:
        entities["possible_names"] = list(set(name_match[:5]))
    # Hashtags
    tags = re.findall(r"#\w+", text)
    if tags:
        entities["hashtags"] = tags[:10]
    # Mentions
    mentions = re.findall(r"@\w+", text)
    if mentions:
        entities["mentions"] = mentions[:10]
    return entities


# ─────────────────────────────────────────────
#  REPORT BUILDER
# ─────────────────────────────────────────────

def build_report(profile_data, entities, google_results, bing_results, username_sites, reverse_img):
    lines = []
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    u = profile_data.get("username", "unknown")
    plat = profile_data.get("platform", "?")

    lines.append("=" * 70)
    lines.append("   SHELLLOCK OSINT REPORT")
    lines.append(f"   Generated: {ts}")
    lines.append("=" * 70)
    lines.append("")
    lines.append(f"  TARGET     : @{u}")
    lines.append(f"  PLATFORM   : {plat}")
    lines.append(f"  PROFILE URL: {profile_data.get('profile_url','?')}")
    lines.append("")
    lines.append("─" * 70)
    lines.append("  PROFILE DATA")
    lines.append("─" * 70)
    for k, v in profile_data.items():
        if k not in ("platform","username") and v:
            lines.append(f"  {k.upper():<20}: {v}")
    lines.append("")
    if entities:
        lines.append("─" * 70)
        lines.append("  EXTRACTED ENTITIES FROM BIO/DESCRIPTION")
        lines.append("─" * 70)
        for k, v in entities.items():
            if isinstance(v, list):
                lines.append(f"  {k.upper():<20}: {', '.join(str(i) for i in v)}")
            else:
                lines.append(f"  {k.upper():<20}: {v}")
        lines.append("")
    if reverse_img:
        lines.append("─" * 70)
        lines.append("  REVERSE IMAGE SEARCH LINKS")
        lines.append("─" * 70)
        for engine, url in reverse_img.items():
            lines.append(f"  {engine.upper():<20}: {url}")
        lines.append("")
    if username_sites[0]:
        lines.append("─" * 70)
        lines.append(f"  USERNAME FOUND ON {len(username_sites[0])} SITES")
        lines.append("─" * 70)
        for site, url in username_sites[0]:
            lines.append(f"  ✓ {site:<25}: {url}")
        lines.append("")
    if google_results:
        lines.append("─" * 70)
        lines.append("  GOOGLE SEARCH RESULTS")
        lines.append("─" * 70)
        for i, r in enumerate(google_results, 1):
            lines.append(f"  [{i}] {r['title']}")
            lines.append(f"      {r['url']}")
            if r.get("snippet"):
                lines.append(f"      {r['snippet'][:120]}")
        lines.append("")
    if bing_results:
        lines.append("─" * 70)
        lines.append("  BING SEARCH RESULTS")
        lines.append("─" * 70)
        for i, r in enumerate(bing_results, 1):
            lines.append(f"  [{i}] {r['title']}")
            lines.append(f"      {r['url']}")
            if r.get("snippet"):
                lines.append(f"      {r['snippet'][:120]}")
        lines.append("")
    lines.append("=" * 70)
    lines.append("  END OF REPORT — ShelLock OSINT Engine")
    lines.append("=" * 70)
    return "\n".join(lines)


def save_report(report_text, username, platform):
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    fname = f"shelllock_{platform}_{clean_username(username)}_{ts}.txt"
    output_dir = Path.home() / "ShelLock_Reports"
    output_dir.mkdir(exist_ok=True)
    fpath = output_dir / fname
    with open(fpath, "w", encoding="utf-8") as f:
        f.write(report_text)
    return str(fpath)


# ─────────────────────────────────────────────
#  DISPLAY RESULTS IN TERMINAL
# ─────────────────────────────────────────────

def display_profile(data):
    section("▶  PROFILE DATA")
    table = Table(box=box.SIMPLE_HEAVY, border_style="red", show_header=True, header_style="bold red")
    table.add_column("Field", style="bold white", width=22)
    table.add_column("Value", style="cyan")
    skip = {"platform", "username"}
    for k, v in data.items():
        if k in skip or not v:
            continue
        label = k.replace("_", " ").title()
        if isinstance(v, list):
            table.add_row(label, "\n".join(str(i) for i in v[:5]))
        else:
            table.add_row(label, str(v)[:200])
    console.print(table)


def display_entities(entities):
    if not entities:
        return
    section("▶  EXTRACTED ENTITIES")
    table = Table(box=box.SIMPLE_HEAVY, border_style="red", show_header=True, header_style="bold red")
    table.add_column("Type", style="bold yellow", width=22)
    table.add_column("Value", style="white")
    for k, v in entities.items():
        label = k.replace("_", " ").upper()
        if isinstance(v, list):
            table.add_row(label, "  |  ".join(str(i) for i in v))
        else:
            table.add_row(label, str(v))
    console.print(table)


def display_reverse_image(links, avatar_url):
    if not links and not avatar_url:
        return
    section("▶  REVERSE IMAGE SEARCH")
    if avatar_url:
        console.print(f"[dim]  Profile picture:[/dim] [yellow]{avatar_url}[/yellow]")
        console.print()
    table = Table(box=box.SIMPLE_HEAVY, border_style="red", show_header=True, header_style="bold red")
    table.add_column("Engine", style="bold white", width=20)
    table.add_column("Search Link", style="cyan")
    for engine, url in links.items():
        table.add_row(engine.replace("_", " ").title(), url)
    console.print(table)


def display_username_hunt(found, not_found):
    section(f"▶  USERNAME HUNT — {len(found)} SITES FOUND")
    if found:
        table = Table(box=box.SIMPLE_HEAVY, border_style="red", show_header=True, header_style="bold red")
        table.add_column("Platform", style="bold green", width=22)
        table.add_column("URL", style="cyan")
        for site, url in found:
            table.add_row(f"✓ {site}", url)
        console.print(table)
    else:
        console.print("[dim]  No matching profiles found on tracked sites.[/dim]")
    console.print(f"\n  [dim]Checked {len(SHERLOCK_SITES)} platforms | Not found: {len(not_found)}[/dim]")


def display_search_results(results, engine):
    if not results:
        return
    section(f"▶  {engine.upper()} SEARCH RESULTS")
    table = Table(box=box.SIMPLE_HEAVY, border_style="red", show_header=True, header_style="bold red")
    table.add_column("#", style="bold white", width=3)
    table.add_column("Title", style="yellow", width=40)
    table.add_column("URL", style="cyan")
    for i, r in enumerate(results, 1):
        table.add_row(str(i), r["title"][:55], r["url"][:80])
    console.print(table)


def display_summary(profile_data, found_sites, report_path):
    section("▶  MISSION COMPLETE")
    u = profile_data.get("username", "?")
    plat = profile_data.get("platform", "?")
    console.print(Panel(
        f"[bold red]Target:[/bold red] [white]@{u}[/white]   [dim]on[/dim]   [bold red]{plat}[/bold red]\n"
        f"[bold red]Sites found:[/bold red] [white]{len(found_sites)}[/white] platforms with this username\n"
        f"[bold red]Report saved:[/bold red] [yellow]{report_path}[/yellow]",
        title="[bold red]ShelLock Report[/bold red]",
        border_style="red",
        padding=(1, 4),
    ))


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────

def usage():
    print_banner()
    console.print("[bold red]  USAGE:[/bold red]")
    console.print("    [white]sherlock [platform] [username][/white]")
    console.print()
    console.print("[bold red]  EXAMPLES:[/bold red]")
    console.print("    [white]sherlock youtube  @mkbhd[/white]")
    console.print("    [white]sherlock instagram elonmusk[/white]")
    console.print("    [white]sherlock tiktok   @charlidamelio[/white]")
    console.print("    [white]sherlock kwai     @username[/white]")
    console.print()
    console.print(f"[dim red]  Supported: {', '.join(SUPPORTED)}[/dim red]")
    console.print()


def main():
    if len(sys.argv) < 3:
        usage()
        sys.exit(0)

    platform  = sys.argv[1].lower()
    username  = sys.argv[2]

    print_banner()

    u = clean_username(username)
    console.print(f"[bold red]  TARGET[/bold red]   → [white]{platform.upper()} / @{u}[/white]")
    console.print(f"[bold red]  TIME  [/bold red]   → [dim]{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}[/dim]")
    console.print()

    # ── STEP 1: Profile scrape ─────────────────
    with Progress(SpinnerColumn(spinner_name="dots", style="red"),
                  TextColumn("[red]{task.description}[/red]"),
                  TimeElapsedColumn(),
                  console=console, transient=True) as prog:

        t1 = prog.add_task("  Scraping profile data...", total=None)
        profile_data = scrape_profile(platform, username)
        prog.update(t1, description="  ✓ Profile data collected")
        time.sleep(0.3)

        t2 = prog.add_task("  Extracting entities from bio...", total=None)
        bio_text = profile_data.get("description","") or profile_data.get("bio","")
        entities = extract_entities(bio_text)
        # also extract from display name
        dn_entities = extract_entities(profile_data.get("display_name",""))
        for k,v in dn_entities.items():
            if k not in entities:
                entities[k] = v
        prog.update(t2, description="  ✓ Entities extracted")
        time.sleep(0.2)

        t3 = prog.add_task("  Launching username hunt across 60+ sites...", total=None)
        found_sites, not_found, errors = check_username_sites(username)
        prog.update(t3, description=f"  ✓ Username hunt done — {len(found_sites)} hits")
        time.sleep(0.2)

        t4 = prog.add_task("  Running Google dork queries...", total=None)
        q1 = f'"{u}" site:{platform}.com'
        q2 = f'"{u}" {platform} profile'
        q3 = f'"{u}" OSINT'
        google_r  = google_dork(q1, 8)
        google_r2 = google_dork(q2, 5)
        google_r += google_r2
        prog.update(t4, description="  ✓ Google results fetched")
        time.sleep(0.2)

        t5 = prog.add_task("  Running Bing queries...", total=None)
        bing_r = bing_search(f'"{u}" {platform}', 8)
        prog.update(t5, description="  ✓ Bing results fetched")
        time.sleep(0.2)

        t6 = prog.add_task("  Generating reverse image search links...", total=None)
        avatar_url = profile_data.get("avatar_url","")
        rev_img = reverse_image_search(avatar_url) if avatar_url else {}
        prog.update(t6, description="  ✓ Reverse image links ready")
        time.sleep(0.2)

        # name-based searches
        possible_names = entities.get("possible_names",[])
        name_google = []
        if possible_names:
            t7 = prog.add_task(f"  Searching real name: {possible_names[0]}...", total=None)
            name_google = google_dork(f'"{possible_names[0]}" {platform}', 5)
            google_r += name_google
            prog.update(t7, description="  ✓ Name search done")
            time.sleep(0.2)

    # ── STEP 2: Display results ────────────────
    display_profile(profile_data)
    display_entities(entities)
    display_reverse_image(rev_img, avatar_url)
    display_username_hunt(found_sites, not_found)
    display_search_results(google_r, "Google")
    display_search_results(bing_r, "Bing")

    # ── STEP 3: Save report ────────────────────
    full_report = build_report(profile_data, entities, google_r, bing_r, (found_sites, not_found), rev_img)
    report_path = save_report(full_report, username, platform)

    display_summary(profile_data, found_sites, report_path)


if __name__ == "__main__":
    main()
