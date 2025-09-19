#!/usr/bin/env python3
"""
Test script for AI Meme Generator
Tests the core functionality without running the full Streamlit app
"""

from trending_fetcher import TrendingFetcher
from meme_generator import MemeGenerator
import os

def test_trending_fetcher():
    """Test the trending topics fetcher"""
    print("🔍 Testing Trending Fetcher...")
    fetcher = TrendingFetcher()
    
    # Test Reddit API
    trending = fetcher.get_reddit_trending(limit=3)
    print(f"✅ Found {len(trending)} trending topics")
    
    for i, topic in enumerate(trending, 1):
        print(f"  {i}. {topic['title'][:60]}... (Score: {topic['score']})")
    
    return trending

def test_meme_generator():
    """Test the meme generator"""
    print("\n🎨 Testing Meme Generator...")
    generator = MemeGenerator()
    
    # Test caption generation
    test_topics = ["AI taking over", "Remote work life", "Climate change"]
    
    for topic in test_topics:
        caption = generator.generate_caption(topic)
        print(f"  Topic: {topic}")
        print(f"  Caption: {caption}")
        
        # Test image generation
        img = generator.create_meme_image(topic, caption)
        filename = f"test_meme_{topic.replace(' ', '_')}.png"
        img.save(filename)
        print(f"  ✅ Saved: {filename}")
        print()

def test_integration():
    """Test the full integration"""
    print("🚀 Testing Full Integration...")
    
    # Get trending topic
    fetcher = TrendingFetcher()
    trending = fetcher.get_reddit_trending(limit=1)
    
    if trending:
        topic = trending[0]['title']
        print(f"Using topic: {topic}")
        
        # Generate meme
        generator = MemeGenerator()
        caption = generator.generate_caption(topic)
        img = generator.create_meme_image(topic, caption)
        
        # Save result
        filename = "integration_test_meme.png"
        img.save(filename)
        print(f"✅ Integration test complete! Saved: {filename}")
        
        # Show suggestions
        suggestions = generator.get_meme_suggestions(topic)
        print(f"💡 Meme suggestions: {', '.join(suggestions)}")
    else:
        print("❌ No trending topics found")

def main():
    """Run all tests"""
    print("🤖 AI Meme Generator - Test Suite")
    print("=" * 50)
    
    try:
        # Test individual components
        trending = test_trending_fetcher()
        test_meme_generator()
        
        # Test integration
        test_integration()
        
        print("\n🎉 All tests completed successfully!")
        print("\n📁 Generated files:")
        for file in os.listdir('.'):
            if file.startswith('test_meme_') or file.startswith('integration_test_'):
                print(f"  - {file}")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
