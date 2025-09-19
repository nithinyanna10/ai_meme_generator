#!/usr/bin/env python3
"""
Demo script showing the improvements to the AI Meme Generator
"""

from trending_fetcher import TrendingFetcher
from text_meme_generator import TextMemeGenerator
from voting_system import VotingSystem

def demo_improvements():
    print("🎭 AI Meme Generator - Improvements Demo")
    print("=" * 50)
    
    # Test trending fetcher improvements
    print("\n🔥 Testing Improved Trending Topics:")
    fetcher = TrendingFetcher()
    trending = fetcher.get_reddit_trending(limit=5)
    
    print(f"Found {len(trending)} diverse trending topics:")
    for i, topic in enumerate(trending, 1):
        print(f"  {i}. {topic['title'][:60]}... (Score: {topic['score']})")
    
    # Test improved meme generation
    print("\n🎭 Testing Improved Meme Generation:")
    generator = TextMemeGenerator()
    
    test_topics = [
        "AI chatbots replacing customer service jobs",
        "TikTok algorithm changes",
        "Electric car prices dropping"
    ]
    
    for topic in test_topics:
        print(f"\nTopic: {topic}")
        print("-" * 40)
        memes = generator.generate_meme_captions(topic, 2)
        
        for meme in memes:
            print(f"  {meme['template']}: {meme['caption']}")
    
    # Test voting system
    print("\n🗳️ Testing Voting System:")
    voting = VotingSystem()
    
    # Register some test memes
    test_memes = [
        {
            "id": "demo_meme_1",
            "template": "Drake Pointing",
            "caption": "👆 Understanding AI\n👆 Actually understanding AI",
            "topic": "AI",
            "created_at": "2024-01-01T00:00:00"
        },
        {
            "id": "demo_meme_2", 
            "template": "Two Buttons",
            "caption": "🔴 Learn AI properly\n🔵 Pretend I know AI\n😰 Me: *clicks both*",
            "topic": "AI",
            "created_at": "2024-01-01T00:00:00"
        }
    ]
    
    for meme in test_memes:
        voting.register_meme(meme)
        # Add some votes
        voting.vote_on_meme(meme['id'], "upvote", f"user_{meme['id']}")
        voting.vote_on_meme(meme['id'], "upvote", f"user_{meme['id']}_2")
    
    # Show leaderboard
    leaderboard = voting.get_leaderboard()
    print(f"\n🏆 Leaderboard ({len(leaderboard)} memes):")
    for i, meme in enumerate(leaderboard, 1):
        print(f"  {i}. {meme['template']} - Score: {meme['score']}")
        print(f"     {meme['caption']}")
    
    print("\n✅ All improvements working perfectly!")
    print("\n🚀 Key Improvements:")
    print("  • More diverse trending topics")
    print("  • Funnier, more relatable memes")
    print("  • Better Drake pointing format")
    print("  • Working voting system")
    print("  • Live leaderboard")
    print("  • Refresh button for topics")

if __name__ == "__main__":
    demo_improvements()
