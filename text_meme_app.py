import streamlit as st
import requests
from datetime import datetime
import random
from trending_fetcher import TrendingFetcher
from text_meme_generator import TextMemeGenerator
from voting_system import VotingSystem

# Page config
st.set_page_config(
    page_title="🎭 AI Text Meme Generator",
    page_icon="🎭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 2rem;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .meme-card {
        border: 2px solid #e0e0e0;
        border-radius: 15px;
        padding: 20px;
        margin: 15px 0;
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .meme-caption {
        font-size: 1.2rem;
        font-weight: bold;
        text-align: center;
        margin: 15px 0;
        padding: 15px;
        background: white;
        border-radius: 10px;
        border-left: 5px solid #667eea;
    }
    .vote-buttons {
        display: flex;
        gap: 10px;
        justify-content: center;
        margin: 10px 0;
    }
    .trending-topic {
        background: #e3f2fd;
        padding: 10px;
        border-radius: 8px;
        margin: 5px 0;
        cursor: pointer;
        transition: background 0.3s;
    }
    .trending-topic:hover {
        background: #bbdefb;
    }
    .leaderboard-item {
        background: #f8f9fa;
        padding: 10px;
        border-radius: 8px;
        margin: 5px 0;
        border-left: 4px solid #28a745;
    }
    .stats-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize components
@st.cache_resource
def get_trending_fetcher():
    return TrendingFetcher()

@st.cache_resource
def get_meme_generator():
    return TextMemeGenerator()

@st.cache_resource
def get_voting_system():
    return VotingSystem()

def main():
    # Header
    st.markdown('<h1 class="main-header">🎭 AI Text Meme Generator</h1>', unsafe_allow_html=True)
    st.markdown("### Generate viral text memes from trending topics! 🚀")
    
    # Initialize components
    trending_fetcher = get_trending_fetcher()
    meme_generator = get_meme_generator()
    voting_system = get_voting_system()
    
    # Sidebar
    with st.sidebar:
        st.header("🎯 Controls")
        
        # Manual topic input
        manual_topic = st.text_input("Enter your own topic:", placeholder="e.g., 'AI taking over'", key="manual_topic")
        
        # Number of meme options
        num_options = st.slider("Number of meme options:", 1, 5, 3)
        
        # Generate button
        generate_btn = st.button("🎭 Generate Memes", type="primary", key="generate_btn")
        
        # Refresh trending topics button
        refresh_btn = st.button("🔄 Refresh Topics", key="refresh_btn")
        
        # Auto-generate when manual topic is entered
        if manual_topic and manual_topic.strip():
            st.session_state.auto_generate = True
            st.session_state.selected_topic = manual_topic.strip()
        
        # Clear selection button
        if st.button("🗑️ Clear Selection", key="clear_btn"):
            st.session_state.selected_topic = None
            st.session_state.auto_generate = False
            st.rerun()
        
        st.markdown("---")
        st.markdown("### 📊 How it works:")
        st.markdown("1. 🔍 Fetches trending topics")
        st.markdown("2. 🎭 AI generates text memes")
        st.markdown("3. 🗳️ Vote on your favorites")
        st.markdown("4. 🏆 See the leaderboard")
        st.markdown("5. 🚀 Share viral memes!")
        
        # Show stats
        template_stats = voting_system.get_template_stats()
        if template_stats:
            st.markdown("---")
            st.markdown("### 📈 Popular Templates:")
            for template, stats in list(template_stats.items())[:5]:
                st.write(f"**{template}**: {stats['count']} memes")

    # Main content area
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.header("🔥 Trending Topics")
        
        # Get trending topics (refresh if button clicked)
        if refresh_btn:
            st.cache_data.clear()
        
        trending_data = trending_fetcher.get_reddit_trending(limit=8)
        
        selected_topic = None
        
        # Display trending topics
        for i, topic_data in enumerate(trending_data[:5]):
            topic_title = topic_data['title']
            topic_score = topic_data['score']
            topic_subreddit = topic_data['subreddit']
            
            if st.button(f"📈 {topic_title[:40]}{'...' if len(topic_title) > 40 else ''}", 
                        key=f"topic_{i}"):
                selected_topic = topic_title
                st.session_state.selected_topic = topic_title
            
            # Show additional info
            with st.expander(f"ℹ️ {topic_title[:25]}..."):
                st.write(f"**Score:** {topic_score} upvotes")
                st.write(f"**Subreddit:** r/{topic_subreddit}")
                st.write(f"**Full Title:** {topic_title}")
        
        if manual_topic:
            selected_topic = manual_topic
            st.session_state.selected_topic = manual_topic
    
    with col2:
        st.header("🎭 Generated Memes")
        
        # Check if we should generate memes
        should_generate = (generate_btn or st.session_state.get('auto_generate', False)) and (selected_topic or manual_topic)
        
        if should_generate:
            topic = selected_topic or manual_topic
            # Reset auto_generate flag
            st.session_state.auto_generate = False
            
            with st.spinner("🤖 AI is creating your memes..."):
                # Generate memes
                memes = meme_generator.generate_meme_captions(topic, num_options)
                
                # Register memes in voting system
                for meme in memes:
                    voting_system.register_meme(meme)
                
                # Display memes
                for i, meme in enumerate(memes):
                    with st.container():
                        st.markdown(f'<div class="meme-card">', unsafe_allow_html=True)
                        
                        # Meme template and caption
                        st.markdown(f"**{meme['template']} Meme**")
                        
                        # Add explanation for Drake pointing
                        if meme['template'] == 'Drake Pointing':
                            st.caption("👆 Drake rejecting the first thing, approving the second")
                        
                        st.markdown(f'<div class="meme-caption">{meme["caption"]}</div>', unsafe_allow_html=True)
                        
                        # Vote buttons
                        col_vote1, col_vote2, col_vote3 = st.columns([1, 1, 2])
                        
                        with col_vote1:
                            if st.button("👍", key=f"upvote_{meme['id']}"):
                                result = voting_system.vote_on_meme(meme['id'], "upvote", f"user_{i}")
                                st.success("Voted! 👍")
                                st.rerun()
                        
                        with col_vote2:
                            if st.button("👎", key=f"downvote_{meme['id']}"):
                                result = voting_system.vote_on_meme(meme['id'], "downvote", f"user_{i}")
                                st.success("Voted! 👎")
                                st.rerun()
                        
                        with col_vote3:
                            # Show current stats
                            stats = voting_system.get_meme_stats(meme['id'])
                            st.write(f"👍 {stats['upvotes']} | 👎 {stats['downvotes']} | Score: {stats['score']}")
                        
                        st.markdown('</div>', unsafe_allow_html=True)
        
        elif not (selected_topic or manual_topic):
            st.info("👆 Select a trending topic or enter your own to generate memes!")
    
    # Leaderboard section
    st.markdown("---")
    st.header("🏆 Meme Leaderboard")
    
    leaderboard = voting_system.get_leaderboard(10)
    
    if leaderboard:
        for i, meme in enumerate(leaderboard, 1):
            with st.container():
                st.markdown(f'<div class="leaderboard-item">', unsafe_allow_html=True)
                
                col_rank, col_content, col_score = st.columns([1, 4, 1])
                
                with col_rank:
                    if i == 1:
                        st.write("🥇")
                    elif i == 2:
                        st.write("🥈")
                    elif i == 3:
                        st.write("🥉")
                    else:
                        st.write(f"#{i}")
                
                with col_content:
                    st.write(f"**{meme['template']}** - {meme['topic']}")
                    st.write(meme['caption'])
                
                with col_score:
                    st.write(f"**{meme['score']}** points")
                    st.write(f"👍 {meme['upvotes']}")
                
                st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("No memes yet! Generate some memes to see the leaderboard.")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>Built with ❤️ using Streamlit, ChatGPT, and Reddit API</p>
        <p>🚀 Ready to go viral? Share your favorite memes!</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
