"""
Scrape Google Play Store reviews for MISA Money Keeper
using the unofficial google-play-scraper library.

App ID: vn.com.misa.moneykeeper
"""

import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

try:
    from google_play_scraper import Sort, reviews
except ImportError:
    print("Installing google-play-scraper...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "google-play-scraper", "-q"])
    from google_play_scraper import Sort, reviews

import csv
import json
from datetime import datetime

APP_ID = "vn.com.misa.moneykeeper"
LANG = "vi"
COUNTRY = "vn"

print(f"Fetching reviews for {APP_ID}...")
print(f"Language: {LANG}, Country: {COUNTRY}")
print("=" * 60)

all_reviews = []
continuation_token = None

# Fetch multiple batches (200 per batch, up to 5 batches = 1000 reviews)
for batch in range(1, 11):
    print(f"[Batch {batch}/10] Fetching...")
    result, continuation_token = reviews(
        APP_ID,
        lang=LANG,
        country=COUNTRY,
        sort=Sort.NEWEST,
        count=200,
        continuation_token=continuation_token,
    )
    
    if not result:
        print(f"  -> No more reviews. Stopping.")
        break
    
    all_reviews.extend(result)
    print(f"  -> Got {len(result)} reviews (total: {len(all_reviews)})")
    
    if not continuation_token:
        print("  -> No more pages.")
        break

print(f"\n{'=' * 60}")
print(f"Total reviews fetched: {len(all_reviews)}")

# Filter negative reviews
negative = [r for r in all_reviews if r["score"] <= 3]
negative.sort(key=lambda x: x["score"])

print(f"Negative reviews (1-3 stars): {len(negative)}")

# Rating distribution
print(f"\nRating distribution:")
for star in range(1, 6):
    count = len([r for r in all_reviews if r["score"] == star])
    pct = count / len(all_reviews) * 100 if all_reviews else 0
    bar = "#" * int(pct / 2)
    print(f"  {star} star: {count:4d} ({pct:5.1f}%) {bar}")

# ── Save ALL to CSV ──
csv_all = "gplay_all_reviews.csv"
fieldnames = ["score", "title", "content", "userName", "at", "appVersion",
              "thumbsUpCount", "reviewId", "replyContent", "repliedAt"]

with open(csv_all, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
    writer.writeheader()
    for r in all_reviews:
        row = {
            "score": r.get("score", ""),
            "title": r.get("title", "") or "",
            "content": r.get("content", "") or "",
            "userName": r.get("userName", "") or "",
            "at": str(r.get("at", ""))[:19] if r.get("at") else "",
            "appVersion": r.get("appVersion", "") or "",
            "thumbsUpCount": r.get("thumbsUpCount", 0),
            "reviewId": r.get("reviewId", "") or "",
            "replyContent": r.get("replyContent", "") or "",
            "repliedAt": str(r.get("repliedAt", ""))[:19] if r.get("repliedAt") else "",
        }
        writer.writerow(row)
print(f"\nSaved all reviews to: {csv_all}")

# ── Save NEGATIVE to CSV ──
csv_neg = "gplay_negative_reviews.csv"
with open(csv_neg, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
    writer.writeheader()
    for r in negative:
        row = {
            "score": r.get("score", ""),
            "title": r.get("title", "") or "",
            "content": r.get("content", "") or "",
            "userName": r.get("userName", "") or "",
            "at": str(r.get("at", ""))[:19] if r.get("at") else "",
            "appVersion": r.get("appVersion", "") or "",
            "thumbsUpCount": r.get("thumbsUpCount", 0),
            "reviewId": r.get("reviewId", "") or "",
            "replyContent": r.get("replyContent", "") or "",
            "repliedAt": str(r.get("repliedAt", ""))[:19] if r.get("repliedAt") else "",
        }
        writer.writerow(row)
print(f"Saved negative reviews to: {csv_neg}")

# ── Generate Markdown ──
md_file = "gplay_negative_reviews.md"
with open(md_file, "w", encoding="utf-8") as f:
    f.write("# MISA Money Keeper -- Danh gia tieu cuc (1-3 sao) tu Google Play VN\n\n")
    f.write(f"> Tong so review lay duoc: **{len(all_reviews)}**\n")
    f.write(f"> So review tieu cuc (<=3 sao): **{len(negative)}**\n")
    f.write(f"> Ngay lay du lieu: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")
    
    # Stats
    f.write("## Thong ke tong quan\n\n")
    f.write("| So sao | So luong | Ty le |\n")
    f.write("|--------|----------|--------|\n")
    for star in range(1, 6):
        count = len([r for r in all_reviews if r["score"] == star])
        pct = (count / len(all_reviews) * 100) if all_reviews else 0
        f.write(f"| {star} sao | {count} | {pct:.1f}% |\n")
    f.write(f"| **Tong** | **{len(all_reviews)}** | **100%** |\n\n")
    
    f.write("---\n\n")
    f.write("## Chi tiet review tieu cuc\n\n")
    
    for i, r in enumerate(negative, 1):
        stars = "*" * r["score"]
        content = (r.get("content") or "").replace("\n", " ").strip()
        username = r.get("userName", "N/A")
        date = str(r.get("at", ""))[:10]
        version = r.get("appVersion", "N/A") or "N/A"
        thumbs = r.get("thumbsUpCount", 0)
        reply = (r.get("replyContent") or "").replace("\n", " ").strip()
        
        f.write(f"### {i}. [{r['score']} sao] \n\n")
        f.write(f"- **Tac gia:** {username}\n")
        f.write(f"- **Ngay:** {date}\n")
        f.write(f"- **Phien ban app:** {version}\n")
        f.write(f"- **Thumbs up:** {thumbs}\n\n")
        f.write(f"> {content}\n\n")
        
        if reply:
            f.write(f"**Phan hoi tu MISA:**\n> {reply}\n\n")
        
        f.write("---\n\n")

print(f"Saved markdown report to: {md_file}")

# ── Print some highlights ──
print(f"\n{'=' * 60}")
print(f"TOP NEGATIVE REVIEWS (first 20 of {len(negative)}):")
print(f"{'=' * 60}\n")

for i, r in enumerate(negative[:20], 1):
    content = (r.get("content") or "").replace("\n", " ")[:200]
    username = r.get("userName", "N/A")
    date = str(r.get("at", ""))[:10]
    thumbs = r.get("thumbsUpCount", 0)
    print(f"{i}. [{r['score']} star] by {username} ({date}) [+{thumbs}]")
    print(f"   {content}")
    print()
