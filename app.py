import streamlit as st
import requests
from PIL import Image
import io
import base64
from datetime import datetime
import random
import re
from trending_fetcher import TrendingFetcher
from meme_generator import MemeGenerator

# Page config
st.set_page_config(
    page_title="🤖 AI Meme Generator",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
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
    .meme-container {
        border: 2px solid #e0e0e0;
        border-radius: 10px;
        padding: 20px;
        margin: 20px 0;
        background: #f9f9f9;
    }
    .trending-topic {
        background: #e3f2fd;
        padding: 10px;
        border-radius: 5px;
        margin: 5px 0;
        cursor: pointer;
    }
    .trending-topic:hover {
        background: #bbdefb;
    }
</style>
""", unsafe_allow_html=True)

# Initialize components
@st.cache_resource
def get_trending_fetcher():
    return TrendingFetcher()

@st.cache_resource
def get_meme_generator():
    return MemeGenerator()

def main():
    # Header
    st.markdown('<h1 class="main-header">🤖 AI Meme Generator</h1>', unsafe_allow_html=True)
    st.markdown("### Generate viral memes from trending topics using AI! 🚀")
    
    # Sidebar
    with st.sidebar:
        st.header("🎯 Controls")
        
        # Manual topic input
        manual_topic = st.text_input("Or enter your own topic:", placeholder="e.g., 'AI taking over'", key="manual_topic")
        
        # Generate button
        generate_btn = st.button("🎨 Generate Meme", type="primary", key="generate_btn")
        
        # Auto-generate when manual topic is entered
        if manual_topic and manual_topic.strip():
            st.session_state.auto_generate = True
            st.session_state.selected_topic = manual_topic.strip()
        
        st.markdown("---")
        st.markdown("### 📊 How it works:")
        st.markdown("1. 🔍 Fetches trending topics")
        st.markdown("2. 🤖 AI generates meme concept")
        st.markdown("3. 🎨 Creates image with Stable Diffusion")
        st.markdown("4. 📝 Adds funny caption")
        st.markdown("5. 🚀 Ready to go viral!")
    
    # Main content area
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.header("🔥 Trending Topics")
        
        # Get trending topics
        trending_fetcher = get_trending_fetcher()
        trending_data = trending_fetcher.get_reddit_trending(limit=8)
        
        selected_topic = None
        
        # Display trending topics
        for i, topic_data in enumerate(trending_data[:5]):
            topic_title = topic_data['title']
            topic_score = topic_data['score']
            topic_subreddit = topic_data['subreddit']
            
            if st.button(f"📈 {topic_title[:50]}{'...' if len(topic_title) > 50 else ''}", 
                        key=f"topic_{i}"):
                selected_topic = topic_title
                st.session_state.selected_topic = topic_title
            
            # Show additional info
            with st.expander(f"ℹ️ {topic_title[:30]}..."):
                st.write(f"**Score:** {topic_score} upvotes")
                st.write(f"**Subreddit:** r/{topic_subreddit}")
                st.write(f"**Full Title:** {topic_title}")
        
        if manual_topic:
            selected_topic = manual_topic
            st.session_state.selected_topic = manual_topic
    
    with col2:
        st.header("🎨 Generated Meme")
        
        # Check if we should generate a meme
        should_generate = (generate_btn or st.session_state.get('auto_generate', False)) and (selected_topic or manual_topic)
        
        if should_generate:
            topic = selected_topic or manual_topic
            # Reset auto_generate flag
            st.session_state.auto_generate = False
            
            with st.spinner("🤖 AI is creating your meme..."):
                # Initialize meme generator
                meme_generator = get_meme_generator()
                
                # Generate caption
                caption = meme_generator.generate_caption(topic)
                
                # Generate meme image
                image = meme_generator.create_meme_image(topic, caption)
                
                if image:
                    # Display the meme
                    st.image(image, caption=caption, use_container_width=True)
                    
                    # Show meme suggestions
                    suggestions = meme_generator.get_meme_suggestions(topic)
                    st.markdown("**💡 Other meme ideas for this topic:**")
                    for suggestion in suggestions:
                        st.write(f"• {suggestion}")
                    
                    # Download button
                    img_buffer = io.BytesIO()
                    image.save(img_buffer, format='PNG')
                    img_buffer.seek(0)
                    
                    st.download_button(
                        label="📥 Download Meme",
                        data=img_buffer.getvalue(),
                        file_name=f"meme_{topic.replace(' ', '_')[:20]}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png",
                        mime="image/png"
                    )
                    
                    # Show generation details
                    with st.expander("🔍 Generation Details"):
                        st.write(f"**Topic:** {topic}")
                        st.write(f"**Caption:** {caption}")
                        st.write(f"**Generated at:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                        st.write(f"**Style:** AI-generated meme")
                else:
                    st.error("Failed to generate meme. Please try again.")
        
        elif not (selected_topic or manual_topic):
            st.info("👆 Select a trending topic or enter your own to generate a meme!")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>Built with ❤️ using Streamlit, Hugging Face, and Reddit API</p>
        <p>🚀 Ready to go viral? Share your memes!</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
