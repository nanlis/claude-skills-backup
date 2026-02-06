#!/usr/bin/env python3
"""
Generate 3 content directions for X/Twitter posts.

Usage:
    python spark_three.py --topic "Gemini 2.5 Flash" --context "faster, cheaper"
    python spark_three.py --quote-url "https://x.com/xxx/status/xxx" --angle "my experiments"
"""

import argparse
import json
import os
from pathlib import Path
from datetime import datetime

SKILL_ROOT = Path(__file__).parent.parent


def load_strategies():
    """Load writing strategies from references."""
    strategies_path = SKILL_ROOT / "references" / "writing_strategies.md"
    if strategies_path.exists():
        return strategies_path.read_text(encoding='utf-8')
    return ""


def load_user_dna():
    """Load user's language DNA patterns."""
    dna_path = SKILL_ROOT / "references" / "user_dna.md"
    if dna_path.exists():
        return dna_path.read_text(encoding='utf-8')
    return ""


def load_top_posts():
    """Load user's high-performance posts."""
    posts_path = SKILL_ROOT / "assets" / "your_top_posts.json"
    if posts_path.exists():
        with open(posts_path, encoding='utf-8') as f:
            return json.load(f)
    return []


def find_relevant_examples(topic, top_posts, limit=3):
    """Find relevant example posts based on topic keywords."""
    # Simple keyword matching (can be enhanced with embeddings)
    topic_lower = topic.lower()
    scored_posts = []

    for post in top_posts:
        text_lower = post.get('text', '').lower()
        # Score based on keyword overlap
        score = sum(1 for word in topic_lower.split() if word in text_lower)
        if score > 0:
            scored_posts.append((score, post))

    # Sort by score and views
    scored_posts.sort(key=lambda x: (x[0], x[1].get('stats', {}).get('views', 0)), reverse=True)
    return [post for _, post in scored_posts[:limit]]


def generate_directions(topic, context, quote_url=None, angle=None):
    """Generate 3 content directions."""

    strategies = load_strategies()
    user_dna = load_user_dna()
    top_posts = load_top_posts()

    # Find relevant examples
    relevant_examples = find_relevant_examples(topic, top_posts)

    # Build prompt context
    prompt_parts = [
        f"Topic: {topic}",
        f"Context: {context}" if context else "",
        f"Quote URL: {quote_url}" if quote_url else "",
        f"Angle: {angle}" if angle else "",
        "\n--- Your Language DNA ---",
        user_dna if user_dna else "No DNA profile loaded",
        "\n--- Writing Strategies ---",
        strategies if strategies else "No strategies loaded",
        "\n--- Relevant Examples ---"
    ]

    for i, example in enumerate(relevant_examples, 1):
        views = example.get('stats', {}).get('views', 0)
        text_preview = example.get('text', '')[:200]
        prompt_parts.append(f"\nExample {i} ({views:,} views):\n{text_preview}...")

    context_text = "\n".join(filter(None, prompt_parts))

    return {
        "topic": topic,
        "context": context,
        "quote_url": quote_url,
        "angle": angle,
        "timestamp": datetime.now().isoformat(),
        "context_loaded": context_text,
        "directions": [
            {
                "id": 1,
                "strategy": "suspense",
                "description": "Use unexpected discovery or reversal to create curiosity",
                "prompt": f"Generate a suspense-style direction for: {topic}"
            },
            {
                "id": 2,
                "strategy": "empathy",
                "description": "Start with relatable pain point, then provide solution",
                "prompt": f"Generate an empathy-style direction for: {topic}"
            },
            {
                "id": 3,
                "strategy": "surprise",
                "description": "Share unexpected experience or result",
                "prompt": f"Generate a surprise-style direction for: {topic}"
            }
        ],
        "next_steps": [
            "Choose one direction",
            "Write the full post based on your DNA patterns",
            "Decide if this is a series intro (A) or standalone",
            "After publishing, run track_performance.py"
        ]
    }


def main():
    parser = argparse.ArgumentParser(description="Generate 3 content directions for X posts")
    parser.add_argument("--topic", required=True, help="Topic keyword(s)")
    parser.add_argument("--context", help="Additional context about the topic")
    parser.add_argument("--quote-url", help="URL of post to quote (for quote-based series)")
    parser.add_argument("--angle", help="Your angle/approach (for quote-based series)")
    parser.add_argument("--output", help="Output JSON file path")

    args = parser.parse_args()

    result = generate_directions(
        topic=args.topic,
        context=args.context or "",
        quote_url=args.quote_url,
        angle=args.angle
    )

    # Output
    output_json = json.dumps(result, ensure_ascii=False, indent=2)

    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(output_json, encoding='utf-8')
        print(f"Directions saved to: {output_path}")
    else:
        print(output_json)

    return 0


if __name__ == "__main__":
    exit(main())
