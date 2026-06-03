import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

"""
Scrape App Store reviews for MISA Money Keeper
via Apple's public RSS feed.

App ID: 865818973
Store: Vietnam (vn)

Outputs:
  - misa_all_reviews.csv        (all reviews)
  - misa_negative_reviews.csv   (1-3 star reviews only)
  - misa_negative_reviews.md    (formatted markdown for evidence pack)
"""

import json
import csv
import time
import urllib.request
import urllib.error
from datetime import datetime

APP_ID = "865818973"
COUNTRY = "vn"
MAX_PAGES = 10  # Apple RSS supports up to 10 pages

all_reviews = []

for page in range(1, MAX_PAGES + 1):
    url = (
        f"https://itunes.apple.com/{COUNTRY}/rss/customerreviews"
        f"/page={page}/id={APP_ID}/sortBy=mostRecent/json"
    )
    print(f"[Page {page}/{MAX_PAGES}] Fetching: {url}")

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, urllib.error.HTTPError, json.JSONDecodeError) as e:
        print(f"  [!] Error on page {page}: {e}")
        break

    entries = data.get("feed", {}).get("entry", [])
    if not entries:
        print(f"  -> No more reviews. Stopping.")
        break

    # First entry on page 1 is often the app metadata, skip it
    for entry in entries:
        # Skip app metadata entry (no im:rating)
        if "im:rating" not in entry:
            continue

        review = {
            "rating": int(entry["im:rating"]["label"]),
            "title": entry.get("title", {}).get("label", ""),
            "content": entry.get("content", {}).get("label", ""),
            "author": entry.get("author", {}).get("name", {}).get("label", ""),
            "date": entry.get("updated", {}).get("label", ""),
            "version": entry.get("im:version", {}).get("label", ""),
            "vote_sum": entry.get("im:voteSum", {}).get("label", "0"),
            "vote_count": entry.get("im:voteCount", {}).get("label", "0"),
            "review_id": entry.get("id", {}).get("label", ""),
        }
        all_reviews.append(review)

    count = len([e for e in entries if "im:rating" in e])
    print(f"  -> Got {count} reviews (total so far: {len(all_reviews)})")
    time.sleep(1)  # Be polite

print(f"\n{'='*60}")
print(f"Total reviews fetched: {len(all_reviews)}")

# ── Save ALL reviews to CSV ──
csv_all = "misa_all_reviews.csv"
fieldnames = ["rating", "title", "content", "author", "date", "version",
              "vote_sum", "vote_count", "review_id"]

with open(csv_all, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(all_reviews)
print(f"✅ Saved all reviews to: {csv_all}")

# ── Filter NEGATIVE reviews (1-3 stars) ──
negative = [r for r in all_reviews if r["rating"] <= 3]
negative.sort(key=lambda x: x["rating"])

csv_neg = "misa_negative_reviews.csv"
with open(csv_neg, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(negative)
print(f"✅ Saved negative reviews to: {csv_neg}")

# ── Generate Markdown report ──
md_file = "misa_negative_reviews.md"
with open(md_file, "w", encoding="utf-8") as f:
    f.write("# MISA Money Keeper — Đánh giá tiêu cực (1-3⭐) từ App Store VN\n\n")
    f.write(f"> Tổng số review lấy được: **{len(all_reviews)}**\n")
    f.write(f"> Số review tiêu cực (≤3⭐): **{len(negative)}**\n")
    f.write(f"> Ngày lấy dữ liệu: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")

    # Stats
    f.write("## Thống kê tổng quan\n\n")
    f.write("| Số sao | Số lượng | Tỷ lệ |\n")
    f.write("|--------|----------|--------|\n")
    for star in range(1, 6):
        count = len([r for r in all_reviews if r["rating"] == star])
        pct = (count / len(all_reviews) * 100) if all_reviews else 0
        emoji = "🔴" if star <= 2 else ("🟡" if star == 3 else "🟢")
        f.write(f"| {emoji} {star}⭐ | {count} | {pct:.1f}% |\n")
    f.write(f"| **Tổng** | **{len(all_reviews)}** | **100%** |\n\n")

    f.write("---\n\n")
    f.write("## Chi tiết review tiêu cực\n\n")

    if not negative:
        f.write("*Không tìm thấy review tiêu cực nào.*\n")
    else:
        for i, r in enumerate(negative, 1):
            stars = "⭐" * r["rating"]
            f.write(f"### {i}. {stars} — \"{r['title']}\"\n\n")
            f.write(f"- **Tác giả:** {r['author']}\n")
            f.write(f"- **Ngày:** {r['date'][:10] if r['date'] else 'N/A'}\n")
            f.write(f"- **Phiên bản app:** {r['version']}\n")
            f.write(f"- **Votes:** {r['vote_sum']} helpful / {r['vote_count']} total\n\n")
            f.write(f"> {r['content']}\n\n")
            f.write("---\n\n")

    # Summary of pain themes
    f.write("## Phân loại Pain Points từ Review\n\n")
    f.write("*(Cần phân tích thủ công sau khi đọc các review trên)*\n\n")
    f.write("| Chủ đề Pain | Số review liên quan | Ví dụ quote |\n")
    f.write("|---|---|---|\n")
    f.write("| Hỗ trợ khách hàng kém |  |  |\n")
    f.write("| Lỗi đồng bộ/mất dữ liệu |  |  |\n")
    f.write("| Giao diện phức tạp |  |  |\n")
    f.write("| Phân loại giao dịch sai |  |  |\n")
    f.write("| Nhập liệu thủ công mệt |  |  |\n")
    f.write("| Lỗi kỹ thuật/crash |  |  |\n")
    f.write("| Tính năng bị thiếu |  |  |\n")

print(f"✅ Saved markdown report to: {md_file}")

# ── Print negative reviews summary to console ──
print(f"\n{'='*60}")
print(f"NEGATIVE REVIEWS (≤3⭐): {len(negative)} / {len(all_reviews)} total")
print(f"{'='*60}\n")

for i, r in enumerate(negative, 1):
    stars = "★" * r["rating"] + "☆" * (5 - r["rating"])
    print(f"{i}. [{stars}] \"{r['title']}\"")
    print(f"   Author: {r['author']} | Date: {r['date'][:10] if r['date'] else 'N/A'} | Ver: {r['version']}")
    content_short = r["content"][:200] + "..." if len(r["content"]) > 200 else r["content"]
    print(f"   {content_short}")
    print()
