#!/usr/bin/env python3
"""
Track post performance and update learning database.

Usage:
    python track_performance.py --post-id "2017887736095527232" --views 358 --likes 2
    python track_performance.py --post-id "xxx" --views 27000 --likes 47 --strategy "suspense"
"""

import argparse
import json
from pathlib import Path
from datetime import datetime

SKILL_ROOT = Path(__file__).parent.parent


def load_database():
    """Load existing performance database."""
    db_path = SKILL_ROOT / "data" / "performance.json"
    if db_path.exists():
        with open(db_path, encoding='utf-8') as f:
            return json.load(f)
    return {"posts": [], "stats": {}}


def save_database(data):
    """Save performance database."""
    db_path = SKILL_ROOT / "data" / "performance.json"
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with open(db_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def update_top_posts(post_data):
    """Update top posts asset file if this post qualifies."""
    top_posts_path = SKILL_ROOT / "assets" / "your_top_posts.json"

    # Load existing top posts
    if top_posts_path.exists():
        with open(top_posts_path, encoding='utf-8') as f:
            top_posts = json.load(f)
    else:
        top_posts = []

    # Check if post already exists
    existing = next((p for p in top_posts if p.get('id') == post_data['id']), None)

    if existing:
        # Update existing post
        existing.update(post_data)
    else:
        # Add new post
        top_posts.append(post_data)

    # Sort by views and keep top 50
    top_posts.sort(key=lambda x: x.get('stats', {}).get('views', 0), reverse=True)
    top_posts = top_posts[:50]

    # Save
    top_posts_path.parent.mkdir(parents=True, exist_ok=True)
    with open(top_posts_path, 'w', encoding='utf-8') as f:
        json.dump(top_posts, f, ensure_ascii=False, indent=2)

    return len(top_posts), existing is not None


def track_post(post_id, views, likes, replies=0, retweets=0, strategy=None, direction_id=None, notes=None):
    """Track a post's performance."""

    db = load_database()

    # Create post record
    post_record = {
        "id": post_id,
        "timestamp": datetime.now().isoformat(),
        "stats": {
            "views": views,
            "likes": likes,
            "replies": replies,
            "retweets": retweets
        },
        "metadata": {
            "strategy": strategy,
            "direction_id": direction_id,
            "notes": notes
        }
    }

    # Add to database
    db["posts"].append(post_record)

    # Update stats
    if strategy:
        if "by_strategy" not in db["stats"]:
            db["stats"]["by_strategy"] = {}

        if strategy not in db["stats"]["by_strategy"]:
            db["stats"]["by_strategy"][strategy] = {
                "count": 0,
                "total_views": 0,
                "avg_views": 0
            }

        strategy_stats = db["stats"]["by_strategy"][strategy]
        strategy_stats["count"] += 1
        strategy_stats["total_views"] += views
        strategy_stats["avg_views"] = strategy_stats["total_views"] / strategy_stats["count"]

    # Save database
    save_database(db)

    # Update top posts if views > 1000
    is_top = False
    if views >= 1000:
        count, updated = update_top_posts(post_record)
        is_top = True
        action = "updated" if updated else "added"
        print(f"Top post {action}: #{post_id} (now have {count} top posts)")

    # Print summary
    print(f"\nPost tracked: {post_id}")
    print(f"Views: {views:,} | Likes: {likes} | Replies: {replies} | Retweets: {retweets}")
    if strategy:
        print(f"Strategy: {strategy}")
        strategy_stats = db["stats"]["by_strategy"][strategy]
        print(f"Strategy avg views: {strategy_stats['avg_views']:,.0f} (n={strategy_stats['count']})")
    if is_top:
        print(f"Status: TOP POST")

    return post_record


def main():
    parser = argparse.ArgumentParser(description="Track post performance")
    parser.add_argument("--post-id", required=True, help="Post ID")
    parser.add_argument("--views", type=int, required=True, help="View count")
    parser.add_argument("--likes", type=int, required=True, help="Like count")
    parser.add_argument("--replies", type=int, default=0, help="Reply count")
    parser.add_argument("--retweets", type=int, default=0, help="Retweet count")
    parser.add_argument("--strategy", help="Strategy used (suspense/empathy/surprise)")
    parser.add_argument("--direction-id", type=int, help="Direction ID (1-3)")
    parser.add_argument("--notes", help="Additional notes")

    args = parser.parse_args()

    track_post(
        post_id=args.post_id,
        views=args.views,
        likes=args.likes,
        replies=args.replies,
        retweets=args.retweets,
        strategy=args.strategy,
        direction_id=args.direction_id,
        notes=args.notes
    )

    return 0


if __name__ == "__main__":
    exit(main())
