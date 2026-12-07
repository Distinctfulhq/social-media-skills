#!/usr/bin/env python3
"""Fetch public posts and comments from YouTube and Bluesky, and score posts against their usual.

Every command prints JSON. Standard library only, Python 3.9 or newer.

  fetch.py youtube-channel @handle|UC...|URL
  fetch.py youtube-search "words the buyers use" [--any-date]
  fetch.py youtube-video VIDEO_ID|URL
  fetch.py youtube-comments VIDEO_ID|URL [--max 200]
  fetch.py bluesky-posts handle [--max 300]
  fetch.py bluesky-replies POST_URL|AT_URI [--max 200]
  fetch.py score posts.json [--older-than DAYS] [--around DAYS] [--min-usual N]

youtube-comments uses the official YouTube Data API when YOUTUBE_API_KEY is set,
falls back to the request youtube.com makes when you scroll to the comments, and
exits with code 2 when neither works, so the agent can ask the user to paste them.
"""
import argparse
import datetime as dt
import json
import os
import re
import statistics
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36", "Accept-Language": "en-US,en;q=0.9"}
TODAY = dt.date.today()


def get(url, data=None, headers=None):
    req = urllib.request.Request(url, data=data, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def initial_data(html, name="ytInitialData"):
    i = html.index("{", html.index(name))
    return json.JSONDecoder().raw_decode(html[i:])[0]


def walk(o, key, out=None):
    out = [] if out is None else out
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key:
                out.append(v)
            walk(v, key, out)
    elif isinstance(o, list):
        for v in o:
            walk(v, key, out)
    return out


def count(text):
    if not text:
        return None
    m = re.search(r"(\d[\d.,]*)\s*(thousand|million|billion|[KMB]?)", text.replace(" ", " "), re.I)
    if not m:
        return 0 if re.search(r"\bno\b", text, re.I) else None
    n = float(m.group(1).replace(",", ""))
    return int(n * {"": 1, "k": 1e3, "t": 1e3, "m": 1e6, "b": 1e9}[m.group(2)[:1].lower()])


def age_days(text):
    m = re.search(r"(\d+)\s*(second|minute|hour|day|week|month|year|mo|s|m|h|d|w|y)s?\s+ago", text or "")
    if not m:
        return None
    unit = m.group(2)
    per = {"second": 0, "s": 0, "minute": 0, "m": 0, "hour": 0, "h": 0, "day": 1, "d": 1, "week": 7, "w": 7, "month": 31, "mo": 31, "year": 365, "y": 365}[unit]
    return int(m.group(1)) * per


def days_since(iso):
    return (TODAY - dt.date.fromisoformat(iso[:10])).days


def video_id(s):
    m = re.search(r"(?:v=|youtu\.be/|shorts/|live/)([\w-]{11})", s)
    return m.group(1) if m else s


def channel_id(s):
    if re.fullmatch(r"UC[\w-]{22}", s):
        return s
    if s.startswith("http"):
        url = s
    else:
        url = "https://www.youtube.com/" + (s if s.startswith("@") else "@" + s)
    m = re.search(r'"externalId":"(UC[\w-]{22})"', get(url))
    if not m:
        sys.exit(f"No YouTube channel found for {s}")
    return m.group(1)


def youtube_feed(cid):
    ns = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015", "media": "http://search.yahoo.com/mrss/"}
    root = ET.fromstring(get(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}"))
    posts = []
    for e in root.findall("a:entry", ns):
        link = e.find("a:link", ns).get("href")
        stats = e.find("media:group/media:community/media:statistics", ns)
        rating = e.find("media:group/media:community/media:starRating", ns)
        published = e.find("a:published", ns).text
        posts.append({
            "id": e.find("yt:videoId", ns).text,
            "url": link,
            "title": e.find("a:title", ns).text,
            "kind": "short" if "/shorts/" in link else "long",
            "date": published[:10],
            "age_days": days_since(published),
            "views": int(stats.get("views")) if stats is not None else None,
            "likes": int(rating.get("count")) if rating is not None else None,
            "exact": True,
        })
    return posts


def youtube_tab(cid, tab):
    data = initial_data(get(f"https://www.youtube.com/channel/{cid}/{tab}"))
    posts, upcoming = [], set()
    if tab == "videos":
        for x in walk(data, "lockupViewModel"):
            if x.get("contentType") != "LOCKUP_CONTENT_TYPE_VIDEO":
                continue
            meta = x["metadata"]["lockupMetadataViewModel"]
            parts = [p.get("text", {}).get("content", "") for ps in walk(meta, "metadataParts") for p in ps]
            age = next((age_days(p) for p in parts if age_days(p) is not None), None)
            if age is None:
                upcoming.add(x["contentId"])
                continue
            posts.append({
                "id": x["contentId"],
                "url": f"https://www.youtube.com/watch?v={x['contentId']}",
                "title": meta["title"]["content"],
                "kind": "long",
                "date": None,
                "age_days": age,
                "views": next((count(p) for p in parts if age_days(p) is None and count(p) is not None), None),
                "likes": None,
                "exact": False,
            })
    else:
        for i, x in enumerate(walk(data, "shortsLockupViewModel")):
            vid = (walk(x, "videoId") or [None])[0]
            if not vid:
                continue
            posts.append({
                "id": vid,
                "url": f"https://www.youtube.com/shorts/{vid}",
                "title": x["overlayMetadata"]["primaryText"]["content"],
                "kind": "short",
                "date": None,
                "age_days": None,
                "views": count(x["overlayMetadata"].get("secondaryText", {}).get("content")) or count((x.get("accessibilityText") or "").rsplit(",", 1)[-1]),
                "likes": None,
                "exact": False,
                "order": i,
            })
    return posts, upcoming


def cmd_youtube_channel(a):
    cid = channel_id(a.channel)
    notes = ["Feed posts have exact views and dates. Videos-tab posts have rounded views and ages. Shorts-tab posts have rounded views, no dates, and are listed newest first."]
    try:
        feed = youtube_feed(cid)
    except (urllib.error.URLError, ET.ParseError) as e:
        feed = []
        notes.append(f"The feed could not be read: {e}")
    by_id = {p["id"]: p for p in feed}
    for tab in ("videos", "shorts"):
        try:
            posts, upcoming = youtube_tab(cid, tab)
        except (urllib.error.URLError, ValueError, KeyError) as e:
            notes.append(f"The {tab} tab could not be read: {e}")
            continue
        for vid in upcoming:
            by_id.pop(vid, None)
        for p in posts:
            by_id.setdefault(p["id"], p)
    posts = sorted(by_id.values(), key=lambda p: (p["age_days"] is None, p["age_days"] if p["age_days"] is not None else p.get("order", 0)))
    print(json.dumps({"channel_id": cid, "platform": "youtube", "notes": notes, "posts": posts}, indent=1))


def cmd_youtube_search(a):
    url = f"https://www.youtube.com/results?search_query={urllib.parse.quote_plus(a.words)}"
    data = initial_data(get(url if a.any_date else url + "&sp=CAMSBAgEEAE%3D"))
    out = []
    for v in walk(data, "videoRenderer"):
        owner = (walk(v.get("ownerText", {}), "browseId") or [None])[0]
        out.append({
            "id": v["videoId"],
            "url": f"https://www.youtube.com/watch?v={v['videoId']}",
            "title": "".join(r.get("text", "") for r in v.get("title", {}).get("runs", [])),
            "channel": "".join(r.get("text", "") for r in v.get("ownerText", {}).get("runs", [])),
            "channel_id": owner,
            "age_days": age_days(v.get("publishedTimeText", {}).get("simpleText")),
            "views": count(v.get("viewCountText", {}).get("simpleText")),
        })
    print(json.dumps({"search": a.words, "sorted_by": "relevance" if a.any_date else "views", "window": "any date" if a.any_date else "this month", "videos": out}, indent=1))


def cmd_youtube_video(a):
    vid = video_id(a.video)
    player = initial_data(get(f"https://www.youtube.com/watch?v={vid}"), "ytInitialPlayerResponse")
    details = player.get("videoDetails", {})
    micro = player.get("microformat", {}).get("playerMicroformatRenderer", {})
    print(json.dumps({
        "id": vid,
        "title": details.get("title"),
        "date": (micro.get("publishDate") or "")[:10] or None,
        "views": int(details.get("viewCount", 0)),
        "length_seconds": int(details.get("lengthSeconds", 0)),
        "description": (details.get("shortDescription") or "")[:1500],
    }, indent=1))


def comments_from_api(vid, limit, key):
    out, token = [], None
    while len(out) < limit:
        q = {"part": "snippet", "videoId": vid, "maxResults": 100, "order": "relevance", "textFormat": "plainText", "key": key}
        if token:
            q["pageToken"] = token
        data = json.loads(get("https://www.googleapis.com/youtube/v3/commentThreads?" + urllib.parse.urlencode(q)))
        for item in data.get("items", []):
            s = item["snippet"]["topLevelComment"]["snippet"]
            out.append({"text": s["textDisplay"], "author": s.get("authorChannelId", {}).get("value"), "likes": s.get("likeCount", 0), "replies": item["snippet"].get("totalReplyCount", 0), "published": s.get("publishedAt", "")[:10], "by_creator": s.get("authorChannelId", {}).get("value") == item["snippet"].get("channelId")})
        token = data.get("nextPageToken")
        if not token:
            break
    return out[:limit]


def comments_from_page(vid, limit):
    html = get(f"https://www.youtube.com/watch?v={vid}")
    key = re.search(r'"INNERTUBE_API_KEY":"([^"]+)"', html).group(1)
    version = re.search(r'"INNERTUBE_CLIENT_VERSION":"([^"]+)"', html).group(1)
    sections = [s for s in walk(initial_data(html), "itemSectionRenderer") if s.get("sectionIdentifier") == "comment-item-section"]
    token = (walk(sections[0], "token") or [None])[0] if sections else None
    if not token:
        return "off" if "Comments are turned off" in html else None
    out = []
    while token and len(out) < limit:
        body = json.dumps({"context": {"client": {"clientName": "WEB", "clientVersion": version, "hl": "en"}}, "continuation": token}).encode()
        data = json.loads(get(f"https://www.youtube.com/youtubei/v1/next?key={key}", data=body, headers={"Content-Type": "application/json"}))
        for c in walk(data, "commentEntityPayload"):
            props, bar = c.get("properties", {}), c.get("toolbar", {})
            if props.get("replyLevel", 0) != 0:
                continue
            out.append({"text": props.get("content", {}).get("content", ""), "author": c.get("author", {}).get("channelId"), "likes": count(bar.get("likeCountNotliked")) or 0, "replies": count(bar.get("replyCount")) or 0, "published": props.get("publishedTime", ""), "by_creator": c.get("author", {}).get("isCreator", False)})
        token = None
        for action in data.get("onResponseReceivedEndpoints", []):
            items = walk(action, "continuationItems")
            if items and items[-1] and "continuationItemRenderer" in items[-1][-1]:
                token = (walk(items[-1][-1], "token") or [None])[0]
    return out[:limit]


def cmd_youtube_comments(a):
    vid = video_id(a.video)
    key = os.environ.get("YOUTUBE_API_KEY")
    notes = []
    if key:
        try:
            comments = comments_from_api(vid, a.max, key)
            print(json.dumps({"id": vid, "source": "YouTube Data API", "comments": comments}, indent=1))
            return
        except (urllib.error.URLError, ValueError, KeyError) as e:
            notes.append(f"YouTube Data API failed: {e}")
    try:
        comments = comments_from_page(vid, a.max)
    except (urllib.error.URLError, ValueError, KeyError, AttributeError) as e:
        comments = None
        notes.append(f"The comments request failed: {e}")
    if comments in ([], "off"):
        note = "Comments are turned off on this video." if comments == "off" else "This video has no comments yet."
        print(json.dumps({"id": vid, "comments": [], "notes": notes + [note]}, indent=1))
        return
    if comments is None:
        print(json.dumps({"id": vid, "comments": [], "notes": notes + ["No comments could be read. Ask the user to paste them."]}, indent=1))
        sys.exit(2)
    print(json.dumps({"id": vid, "source": "youtube.com comments request (unofficial, may change)", "notes": notes, "comments": comments}, indent=1))


BSKY = "https://public.api.bsky.app/xrpc/"


def bsky(method, **params):
    return json.loads(get(BSKY + method + "?" + urllib.parse.urlencode(params)))


def bsky_post(view):
    rec, author = view["record"], view["author"]
    embed = view.get("embed", {}).get("$type", "")
    created = rec.get("createdAt", view.get("indexedAt", ""))
    return {
        "id": view["uri"],
        "url": f"https://bsky.app/profile/{author['handle']}/post/{view['uri'].rsplit('/', 1)[-1]}",
        "title": rec.get("text", "").split("\n")[0][:200],
        "text": rec.get("text", ""),
        "kind": "video" if "video" in embed else "image" if "images" in embed else "link" if "external" in embed else "text",
        "group": "short video" if "video" in embed else "post",
        "date": created[:10],
        "age_days": days_since(created),
        "views": None,
        "likes": view.get("likeCount", 0),
        "reposts": view.get("repostCount", 0),
        "replies": view.get("replyCount", 0),
        "quotes": view.get("quoteCount", 0),
        "exact": True,
    }


def cmd_bluesky_posts(a):
    posts, cursor = [], None
    while len(posts) < a.max:
        params = {"actor": a.handle.lstrip("@"), "limit": 100, "filter": "posts_no_replies"}
        if cursor:
            params["cursor"] = cursor
        data = bsky("app.bsky.feed.getAuthorFeed", **params)
        for item in data.get("feed", []):
            if "reason" in item:
                continue
            posts.append(bsky_post(item["post"]))
        cursor = data.get("cursor")
        if not cursor or (posts and posts[-1]["age_days"] > 365):
            break
    print(json.dumps({"handle": a.handle, "platform": "bluesky", "notes": ["Bluesky shows no views, so score by likes."], "posts": posts[: a.max]}, indent=1))


def cmd_bluesky_replies(a):
    uri = a.post
    m = re.search(r"bsky\.app/profile/([^/]+)/post/([\w]+)", uri)
    if m:
        uri = f"at://{m.group(1)}/app.bsky.feed.post/{m.group(2)}"
    thread = bsky("app.bsky.feed.getPostThread", uri=uri, depth=3)["thread"]
    root_did = thread["post"]["author"]["did"]
    out = []
    def visit(node, depth):
        for r in node.get("replies", []) or []:
            post = r.get("post")
            if not post:
                continue
            if post["author"]["did"] != root_did:
                out.append({"text": post["record"].get("text", ""), "author": post["author"]["did"], "likes": post.get("likeCount", 0), "replies": post.get("replyCount", 0), "published": post["record"].get("createdAt", "")[:10], "depth": depth})
            visit(r, depth + 1)
    visit(thread, 1)
    out.sort(key=lambda c: -c["likes"])
    print(json.dumps({"post": uri, "platform": "bluesky", "comments": out[: a.max]}, indent=1))


def read_level(n):
    return "normal" if n >= 8 else "rough" if n >= 5 else None


def cmd_score(a):
    raw = json.load(open(a.file)) if a.file != "-" else json.load(sys.stdin)
    posts = raw["posts"] if isinstance(raw, dict) else raw
    metric = "views" if any(p.get("views") is not None for p in posts) else "likes"
    floor = max(100 if metric == "views" else 10, a.min_usual or 0)
    result = {"metric": metric, "groups": {}, "posts": []}
    groups = {}
    for p in posts:
        group = p.get("group") or p.get("kind", "post")
        age = p.get("age_days")
        if p.get(metric) is None:
            result["posts"].append({**p, "group": group, "status": f"not scored: no {metric}", "usual": None, "multiple": None})
        elif age is not None and age < 3:
            result["posts"].append({**p, "group": group, "status": "not scored: under 3 days old", "usual": None, "multiple": None})
        else:
            groups.setdefault(group, []).append(p)
    for group, items in groups.items():
        if a.older_than:
            pool = [o for o in items if o.get("age_days") is not None and o["age_days"] > a.older_than]
        else:
            pool = items
        group_usual = statistics.median(o[metric] for o in pool) if pool else None
        scored = standouts = 0
        for p in items:
            row = {**p, "group": group, "usual": None, "multiple": None}
            if group_usual is not None and group_usual < floor:
                row["status"] = f"not scored: the group's usual {group_usual:g} is under {floor}"
            elif a.around and p.get("age_days") is None:
                row["status"] = "not scored: no date"
            else:
                others = [o for o in pool if o is not p and (not a.around or (o.get("age_days") is not None and abs(o["age_days"] - p["age_days"]) <= a.around))]
                level = read_level(len(others))
                if level is None:
                    row["status"] = f"not scored: only {len(others)} other posts"
                else:
                    usual = statistics.median(o[metric] for o in others)
                    ratio = p[metric] / usual if usual else None
                    row.update(status=level, usual=usual, multiple=round(ratio, 2) if ratio is not None else None, standout=ratio is not None and round(ratio, 2) >= 2)
                    scored += 1
                    standouts += bool(row["standout"])
            result["posts"].append(row)
        result["groups"][group] = {"posts": len(items), "usual": group_usual, "scored": scored, "standouts": standouts}
    result["posts"].sort(key=lambda r: (r["multiple"] is None, -(r["multiple"] or 0)))
    print(json.dumps(result, indent=1))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("youtube-channel"); s.add_argument("channel"); s.set_defaults(fn=cmd_youtube_channel)
    s = sub.add_parser("youtube-search"); s.add_argument("words"); s.add_argument("--any-date", action="store_true"); s.set_defaults(fn=cmd_youtube_search)
    s = sub.add_parser("youtube-video"); s.add_argument("video"); s.set_defaults(fn=cmd_youtube_video)
    s = sub.add_parser("youtube-comments"); s.add_argument("video"); s.add_argument("--max", type=int, default=200); s.set_defaults(fn=cmd_youtube_comments)
    s = sub.add_parser("bluesky-posts"); s.add_argument("handle"); s.add_argument("--max", type=int, default=300); s.set_defaults(fn=cmd_bluesky_posts)
    s = sub.add_parser("bluesky-replies"); s.add_argument("post"); s.add_argument("--max", type=int, default=200); s.set_defaults(fn=cmd_bluesky_replies)
    s = sub.add_parser("score"); s.add_argument("file"); s.add_argument("--older-than", type=int); s.add_argument("--around", type=int); s.add_argument("--min-usual", type=int); s.set_defaults(fn=cmd_score)
    a = p.parse_args()
    try:
        a.fn(a)
    except urllib.error.HTTPError as e:
        sys.exit(f"{e.code} from {e.url}. Use the steps in the skill instead.")
    except urllib.error.URLError as e:
        sys.exit(f"Network error: {e.reason}. Use the steps in the skill instead.")


if __name__ == "__main__":
    main()
