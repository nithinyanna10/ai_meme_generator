"""
Voting System for Meme Generator
Handles voting, leaderboards, and meme statistics
"""

import json
import os
from datetime import datetime, timedelta
from collections import defaultdict

class VotingSystem:
    def __init__(self, data_file="meme_votes.json"):
        self.data_file = data_file
        self.votes_data = self._load_votes_data()
    
    def _load_votes_data(self):
        """Load voting data from file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except:
                return {"votes": {}, "memes": {}, "leaderboard": []}
        return {"votes": {}, "memes": {}, "leaderboard": []}
    
    def _save_votes_data(self):
        """Save voting data to file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.votes_data, f, indent=2)
    
    def vote_on_meme(self, meme_id, vote_type="upvote", user_id="anonymous"):
        """Vote on a meme"""
        if meme_id not in self.votes_data["votes"]:
            self.votes_data["votes"][meme_id] = {"upvotes": 0, "downvotes": 0, "voters": set()}
        
        # Convert set to list for JSON serialization
        if isinstance(self.votes_data["votes"][meme_id]["voters"], set):
            self.votes_data["votes"][meme_id]["voters"] = list(self.votes_data["votes"][meme_id]["voters"])
        
        # Check if user already voted
        if user_id in self.votes_data["votes"][meme_id]["voters"]:
            return {"status": "error", "message": "You already voted on this meme"}
        
        # Add vote
        if vote_type == "upvote":
            self.votes_data["votes"][meme_id]["upvotes"] += 1
        elif vote_type == "downvote":
            self.votes_data["votes"][meme_id]["downvotes"] += 1
        
        # Add user to voters list
        self.votes_data["votes"][meme_id]["voters"].append(user_id)
        
        # Update meme data
        if meme_id in self.votes_data["memes"]:
            self.votes_data["memes"][meme_id]["votes"] = self.votes_data["votes"][meme_id]["upvotes"] - self.votes_data["votes"][meme_id]["downvotes"]
        
        self._save_votes_data()
        self._update_leaderboard()
        
        return {"status": "success", "message": f"Voted {vote_type} on meme {meme_id}"}
    
    def register_meme(self, meme_data):
        """Register a new meme in the voting system"""
        meme_id = meme_data["id"]
        self.votes_data["memes"][meme_id] = {
            "template": meme_data["template"],
            "caption": meme_data["caption"],
            "topic": meme_data["topic"],
            "created_at": meme_data["created_at"],
            "votes": 0
        }
        
        if meme_id not in self.votes_data["votes"]:
            self.votes_data["votes"][meme_id] = {"upvotes": 0, "downvotes": 0, "voters": []}
        
        self._save_votes_data()
        return {"status": "success", "message": f"Registered meme {meme_id}"}
    
    def get_meme_stats(self, meme_id):
        """Get statistics for a specific meme"""
        if meme_id not in self.votes_data["votes"]:
            return {"upvotes": 0, "downvotes": 0, "total_votes": 0, "score": 0}
        
        votes = self.votes_data["votes"][meme_id]
        total_votes = votes["upvotes"] + votes["downvotes"]
        score = votes["upvotes"] - votes["downvotes"]
        
        return {
            "upvotes": votes["upvotes"],
            "downvotes": votes["downvotes"],
            "total_votes": total_votes,
            "score": score
        }
    
    def _update_leaderboard(self):
        """Update the leaderboard with top memes"""
        meme_scores = []
        
        for meme_id, meme_data in self.votes_data["memes"].items():
            stats = self.get_meme_stats(meme_id)
            meme_scores.append({
                "id": meme_id,
                "template": meme_data["template"],
                "caption": meme_data["caption"],
                "topic": meme_data["topic"],
                "score": stats["score"],
                "upvotes": stats["upvotes"],
                "created_at": meme_data["created_at"]
            })
        
        # Sort by score (descending)
        meme_scores.sort(key=lambda x: x["score"], reverse=True)
        
        # Keep top 20
        self.votes_data["leaderboard"] = meme_scores[:20]
        self._save_votes_data()
    
    def get_leaderboard(self, limit=10):
        """Get the current leaderboard"""
        return self.votes_data["leaderboard"][:limit]
    
    def get_trending_memes(self, hours=24, limit=10):
        """Get trending memes from the last N hours"""
        cutoff_time = datetime.now() - timedelta(hours=hours)
        trending = []
        
        for meme_data in self.votes_data["memes"].values():
            created_at = datetime.fromisoformat(meme_data["created_at"])
            if created_at > cutoff_time:
                stats = self.get_meme_stats(meme_data["id"])
                trending.append({
                    "id": meme_data["id"],
                    "template": meme_data["template"],
                    "caption": meme_data["caption"],
                    "topic": meme_data["topic"],
                    "score": stats["score"],
                    "upvotes": stats["upvotes"],
                    "created_at": meme_data["created_at"]
                })
        
        # Sort by score
        trending.sort(key=lambda x: x["score"], reverse=True)
        return trending[:limit]
    
    def get_template_stats(self):
        """Get statistics by meme template"""
        template_stats = defaultdict(lambda: {"count": 0, "total_votes": 0, "avg_score": 0})
        
        for meme_id, meme_data in self.votes_data["memes"].items():
            template = meme_data["template"]
            stats = self.get_meme_stats(meme_id)
            
            template_stats[template]["count"] += 1
            template_stats[template]["total_votes"] += stats["total_votes"]
            template_stats[template]["avg_score"] += stats["score"]
        
        # Calculate averages
        for template, data in template_stats.items():
            if data["count"] > 0:
                data["avg_score"] = data["avg_score"] / data["count"]
        
        return dict(template_stats)

# Test the voting system
if __name__ == "__main__":
    voting = VotingSystem()
    
    print("🗳️ Testing Voting System...")
    
    # Test meme registration
    test_meme = {
        "id": "test_meme_123",
        "template": "Drake Pointing",
        "caption": "👆 Not understanding AI\n👆 Understanding AI",
        "topic": "AI",
        "created_at": datetime.now().isoformat()
    }
    
    result = voting.register_meme(test_meme)
    print(f"Registration: {result}")
    
    # Test voting
    vote_result = voting.vote_on_meme("test_meme_123", "upvote", "user1")
    print(f"Vote: {vote_result}")
    
    # Test stats
    stats = voting.get_meme_stats("test_meme_123")
    print(f"Stats: {stats}")
    
    # Test leaderboard
    leaderboard = voting.get_leaderboard()
    print(f"Leaderboard: {len(leaderboard)} memes")
