"""
Trending Topics Fetcher
Fetches trending topics from Reddit using free API access
"""

import requests
import json
from datetime import datetime, timedelta
import random

class TrendingFetcher:
    def __init__(self):
        self.reddit_base_url = "https://www.reddit.com"
        self.headers = {
            'User-Agent': 'AI_Meme_Generator/1.0 (Educational Purpose)'
        }
    
    def get_reddit_trending(self, subreddit='all', limit=10):
        """
        Fetch trending topics from multiple subreddits for variety
        """
        try:
            # Try multiple subreddits for variety
            subreddits = ['all', 'worldnews', 'technology', 'funny', 'mildlyinteresting', 'todayilearned']
            all_topics = []
            
            for sub in subreddits[:3]:  # Use first 3 subreddits
                try:
                    url = f"{self.reddit_base_url}/r/{sub}/hot.json"
                    params = {
                        'limit': 5,  # Get fewer from each subreddit
                        'raw_json': 1
                    }
                    
                    response = requests.get(url, headers=self.headers, params=params, timeout=5)
                    response.raise_for_status()
                    
                    data = response.json()
                    posts = data.get('data', {}).get('children', [])
                    
                    for post in posts:
                        post_data = post.get('data', {})
                        title = post_data.get('title', '')
                        score = post_data.get('score', 0)
                        
                        # Filter out very short titles and low-score posts
                        if len(title) > 15 and score > 50:
                            all_topics.append({
                                'title': title,
                                'score': score,
                                'subreddit': post_data.get('subreddit', ''),
                                'url': f"https://reddit.com{post_data.get('permalink', '')}"
                            })
                except:
                    continue
            
            # Remove duplicates and sort by score
            seen_titles = set()
            unique_topics = []
            for topic in all_topics:
                if topic['title'] not in seen_titles:
                    seen_titles.add(topic['title'])
                    unique_topics.append(topic)
            
            unique_topics.sort(key=lambda x: x['score'], reverse=True)
            return unique_topics[:limit]
            
        except Exception as e:
            print(f"Error fetching Reddit data: {e}")
            # Return better fallback topics
            return self.get_fallback_topics()
    
    def get_fallback_topics(self):
        """Fallback trending topics when Reddit API is unavailable"""
        return [
            {'title': 'AI chatbots replacing customer service jobs', 'score': 1200, 'subreddit': 'technology'},
            {'title': 'TikTok algorithm changes affecting creators', 'score': 1100, 'subreddit': 'socialmedia'},
            {'title': 'Electric car prices dropping dramatically', 'score': 1000, 'subreddit': 'technology'},
            {'title': 'Remote work vs office work debate continues', 'score': 950, 'subreddit': 'work'},
            {'title': 'Climate change affecting coffee production', 'score': 900, 'subreddit': 'environment'},
            {'title': 'Cryptocurrency regulations getting stricter', 'score': 850, 'subreddit': 'crypto'},
            {'title': 'Space tourism becoming more affordable', 'score': 800, 'subreddit': 'space'},
            {'title': 'Gaming industry layoffs affecting developers', 'score': 750, 'subreddit': 'gaming'},
            {'title': 'Social media addiction studies show concerning results', 'score': 700, 'subreddit': 'psychology'},
            {'title': 'Tech companies implementing 4-day work weeks', 'score': 650, 'subreddit': 'startups'},
            {'title': 'Sustainable fashion becoming mainstream', 'score': 600, 'subreddit': 'fashion'},
            {'title': 'Digital art NFTs losing popularity', 'score': 550, 'subreddit': 'art'}
        ]
    
    def get_trending_keywords(self, limit=5):
        """Extract trending keywords from Reddit posts"""
        posts = self.get_reddit_trending(limit=limit*2)
        keywords = []
        
        for post in posts:
            title = post['title']
            # Extract potential meme-worthy keywords
            words = title.lower().split()
            # Filter for interesting words (not common words)
            interesting_words = [w for w in words if len(w) > 4 and w not in ['this', 'that', 'with', 'from', 'they', 'have', 'been', 'will', 'your', 'when', 'what', 'where', 'there']]
            keywords.extend(interesting_words[:2])  # Take max 2 words per post
        
        return list(set(keywords))[:limit]  # Remove duplicates and limit

# Test the fetcher
if __name__ == "__main__":
    fetcher = TrendingFetcher()
    print("Testing Reddit API...")
    trending = fetcher.get_reddit_trending(limit=5)
    print(f"Found {len(trending)} trending topics:")
    for topic in trending:
        print(f"- {topic['title']} (Score: {topic['score']})")
