# 🤖 AI Meme Generator

A fun and interactive web application that generates viral memes from trending topics using AI! This project combines trending data from Reddit, AI image generation with Stable Diffusion, and smart caption generation to create shareable memes.

## ✨ Features

- 🔥 **Trending Topics**: Fetches current trending topics from Reddit
- 🤖 **AI Image Generation**: Uses Stable Diffusion via Hugging Face for meme images
- 📝 **Smart Captions**: Generates funny, viral-worthy captions
- 🎨 **Custom Topics**: Enter your own topics for personalized memes
- 📥 **Download Ready**: Download memes in high quality
- 🚀 **One-Click Deploy**: Deploy to Streamlit Cloud for free

## 🛠️ Tech Stack

- **Frontend**: Streamlit (Python web framework)
- **Image Generation**: Hugging Face Stable Diffusion API
- **Data Source**: Reddit API (free tier)
- **Deployment**: Streamlit Cloud (free hosting)
- **AI Models**: Transformers, Diffusers

## 🚀 Quick Start

### Local Development

1. **Clone and setup**:
   ```bash
   git clone <your-repo>
   cd ai-meme-generator
   pip install -r requirements.txt
   ```

2. **Run locally**:
   ```bash
   streamlit run app.py
   ```

3. **Open browser**: Navigate to `http://localhost:8501`

### Free Deployment

1. **Push to GitHub**: Upload your code to a GitHub repository
2. **Deploy to Streamlit Cloud**: 
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Connect your GitHub repo
   - Deploy with one click!

## 🎯 How It Works

1. **Data Collection**: Fetches trending topics from Reddit's popular subreddits
2. **AI Processing**: Uses Stable Diffusion to generate meme-style images
3. **Caption Generation**: Creates funny, viral-worthy captions using templates
4. **User Interface**: Clean, intuitive Streamlit interface for easy interaction

## 🔧 Configuration

### Reddit API Setup (Optional)
For enhanced trending data, you can set up Reddit API credentials:

1. Go to [Reddit App Preferences](https://www.reddit.com/prefs/apps)
2. Create a new app
3. Add credentials to your environment variables

### Hugging Face API (Optional)
For better image generation:

1. Create account at [Hugging Face](https://huggingface.co)
2. Get your API token
3. Add to environment variables

## 📱 Usage

1. **Select Topic**: Choose from trending topics or enter your own
2. **Generate**: Click "Generate Meme" button
3. **Download**: Save your meme and share it!

## 🎨 Example Memes

The app generates memes on topics like:
- AI and Machine Learning
- Remote Work Life
- Climate Change
- Cryptocurrency
- Space Exploration
- And many more!

## 🤝 Contributing

Feel free to contribute! This project is perfect for:
- Learning AI/ML integration
- Understanding API usage
- Building fun web applications
- Showcasing technical skills

## 📄 License

MIT License - feel free to use this project for learning and portfolio purposes!

## 🚀 Future Enhancements

- [ ] Real-time trending data from multiple sources
- [ ] More meme templates and styles
- [ ] Social sharing integration
- [ ] Meme history and favorites
- [ ] Advanced AI caption generation
- [ ] Video meme generation

---

**Built with ❤️ for the developer community!**
