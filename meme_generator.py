"""
AI Meme Generator
Generates memes using free AI services and templates
"""

import requests
import json
from PIL import Image, ImageDraw, ImageFont
import io
import random
import os
import openai

class MemeGenerator:
    def __init__(self):
        # Initialize OpenAI API
        openai.api_key = "sk-abcd1234abcd1234abcd1234abcd1234abcd1234"
        
        self.meme_templates = [
            "distracted boyfriend",
            "drake pointing",
            "woman yelling at cat",
            "two buttons",
            "change my mind",
            "this is fine",
            "expanding brain",
            "stonks",
            "willy wonka",
            "first world problems"
        ]
        
        self.caption_templates = [
            "When {topic} hits different",
            "Me trying to understand {topic}",
            "{topic} be like:",
            "POV: You're into {topic}",
            "Nobody: \n{topic}:",
            "*{topic} intensifies*",
            "Plot twist: {topic} was the real villain",
            "{topic} in 2024 be like",
            "How {topic} actually works:",
            "When you realize {topic}",
            "Me explaining {topic} to my friends",
            "{topic} energy",
            "Big {topic} energy",
            "This is fine" if "{topic}" in "everything" else "This is {topic}",
            "Ight imma head out" if "{topic}" in "work" else "Ight imma {topic}"
        ]
    
    def generate_caption(self, topic):
        """Generate a funny caption for the topic using ChatGPT"""
        try:
            client = openai.OpenAI(api_key=openai.api_key)
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a meme caption generator. Create funny, viral-worthy captions for memes. Keep them short, relatable, and humorous. Use popular meme formats like 'When X hits different', 'POV: You are...', 'Nobody: / X:', etc."},
                    {"role": "user", "content": f"Create a funny meme caption about: {topic}"}
                ],
                max_tokens=50,
                temperature=0.8
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"ChatGPT API error: {e}")
            # Fallback to template-based generation
            template = random.choice(self.caption_templates)
            return template.format(topic=topic)
    
    def create_meme_image(self, topic, caption, style="modern"):
        """Create a meme image using PIL"""
        # Create base image with higher resolution
        width, height = 800, 600
        img = Image.new('RGB', (width, height), color='#1a1a1a')  # Dark background
        draw = ImageDraw.Draw(img)
        
        # Try to load a better font
        try:
            # Try different font paths for different systems
            font_paths = [
                "/System/Library/Fonts/Arial.ttf",  # macOS
                "/System/Library/Fonts/Helvetica.ttc",  # macOS
                "/System/Library/Fonts/Impact.ttf",  # macOS Impact font
                "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",  # Linux
                "arial.ttf",  # Windows
            ]
            
            font_large = None
            font_medium = None
            for font_path in font_paths:
                try:
                    font_large = ImageFont.truetype(font_path, 36)
                    font_medium = ImageFont.truetype(font_path, 24)
                    break
                except:
                    continue
            
            if font_large is None:
                font_large = ImageFont.load_default()
                font_medium = ImageFont.load_default()
                
        except:
            font_large = ImageFont.load_default()
            font_medium = ImageFont.load_default()
        
        # Draw background with gradient effect
        self._draw_meme_background(draw, width, height)
        
        # Draw the main caption text (larger and more prominent)
        text_lines = self._wrap_text(caption, 25)  # Wrap at 25 characters
        y_offset = height // 2 - (len(text_lines) * 25)
        
        for i, line in enumerate(text_lines):
            # Calculate text position (centered)
            bbox = draw.textbbox((0, 0), line, font=font_large)
            text_width = bbox[2] - bbox[0]
            x = (width - text_width) // 2
            
            # Draw text with thick outline for meme effect
            outline_width = 3
            for adj_x in range(-outline_width, outline_width + 1):
                for adj_y in range(-outline_width, outline_width + 1):
                    if adj_x != 0 or adj_y != 0:
                        draw.text((x + adj_x, y_offset + adj_y), line, fill='black', font=font_large)
            
            # Draw main text in white
            draw.text((x, y_offset), line, fill='white', font=font_large)
            y_offset += 50
        
        # Add topic as hashtag at bottom
        topic_text = f"#{topic.replace(' ', '').replace(':', '').replace('!', '').replace('?', '')}"
        bbox = draw.textbbox((0, 0), topic_text, font=font_medium)
        text_width = bbox[2] - bbox[0]
        x = (width - text_width) // 2
        
        # Draw hashtag with outline
        for adj_x in range(-2, 3):
            for adj_y in range(-2, 3):
                if adj_x != 0 or adj_y != 0:
                    draw.text((x + adj_x, height - 80 + adj_y), topic_text, fill='black', font=font_medium)
        draw.text((x, height - 80), topic_text, fill='#ff6b6b', font=font_medium)
        
        # Add meme-style decorative elements
        self._add_meme_elements(draw, width, height)
        
        return img
    
    def _draw_meme_background(self, draw, width, height):
        """Draw meme-style background"""
        # Create a gradient background
        for i in range(height):
            # Create a colorful gradient
            r = int(30 + (i / height) * 50)  # Red component
            g = int(20 + (i / height) * 30)  # Green component  
            b = int(40 + (i / height) * 40)  # Blue component
            color = (r, g, b)
            draw.line([(0, i), (width, i)], fill=color)
        
        # Add some geometric patterns
        # Draw diagonal lines for texture
        for i in range(0, width + height, 30):
            draw.line([(i, 0), (i - height, height)], fill=(255, 255, 255, 30), width=1)
        
        # Add corner decorations
        corner_size = 50
        # Top-left corner
        draw.ellipse([0, 0, corner_size, corner_size], fill=(255, 100, 100, 100))
        # Top-right corner  
        draw.ellipse([width - corner_size, 0, width, corner_size], fill=(100, 255, 100, 100))
        # Bottom-left corner
        draw.ellipse([0, height - corner_size, corner_size, height], fill=(100, 100, 255, 100))
        # Bottom-right corner
        draw.ellipse([width - corner_size, height - corner_size, width, height], fill=(255, 255, 100, 100))
    
    def _wrap_text(self, text, max_length):
        """Wrap text to fit within max_length characters per line"""
        words = text.split()
        lines = []
        current_line = []
        
        for word in words:
            if len(' '.join(current_line + [word])) <= max_length:
                current_line.append(word)
            else:
                if current_line:
                    lines.append(' '.join(current_line))
                    current_line = [word]
                else:
                    lines.append(word)  # Single word longer than max_length
        
        if current_line:
            lines.append(' '.join(current_line))
        
        return lines
    
    def _add_meme_elements(self, draw, width, height):
        """Add meme-style decorative elements"""
        # Add some geometric shapes for visual interest
        shapes = []
        
        # Add random circles
        for _ in range(5):
            x = random.randint(50, width - 50)
            y = random.randint(50, height - 50)
            size = random.randint(10, 30)
            color = random.choice(['#ff6b6b', '#4ecdc4', '#45b7d1', '#96ceb4', '#feca57'])
            draw.ellipse([x, y, x + size, y + size], fill=color)
        
        # Add some lines for dynamic effect
        for _ in range(3):
            x1 = random.randint(0, width)
            y1 = random.randint(0, height)
            x2 = random.randint(0, width)
            y2 = random.randint(0, height)
            color = random.choice(['#ffffff', '#ff6b6b', '#4ecdc4'])
            draw.line([(x1, y1), (x2, y2)], fill=color, width=2)
        
        # Add corner brackets for meme effect
        bracket_size = 20
        # Top-left bracket
        draw.line([(20, 20), (20 + bracket_size, 20)], fill='white', width=3)
        draw.line([(20, 20), (20, 20 + bracket_size)], fill='white', width=3)
        
        # Top-right bracket
        draw.line([(width - 20, 20), (width - 20 - bracket_size, 20)], fill='white', width=3)
        draw.line([(width - 20, 20), (width - 20, 20 + bracket_size)], fill='white', width=3)
        
        # Bottom-left bracket
        draw.line([(20, height - 20), (20 + bracket_size, height - 20)], fill='white', width=3)
        draw.line([(20, height - 20), (20, height - 20 - bracket_size)], fill='white', width=3)
        
        # Bottom-right bracket
        draw.line([(width - 20, height - 20), (width - 20 - bracket_size, height - 20)], fill='white', width=3)
        draw.line([(width - 20, height - 20), (width - 20, height - 20 - bracket_size)], fill='white', width=3)
    
    def generate_meme_with_huggingface(self, topic, caption):
        """
        Generate meme using Hugging Face API (free tier)
        This is a placeholder - in production you'd use the actual API
        """
        try:
            # For demo purposes, we'll create a custom image
            # In production, you'd call the Hugging Face API here
            return self.create_meme_image(topic, caption)
        except Exception as e:
            print(f"Error generating image with Hugging Face: {e}")
            return self.create_meme_image(topic, caption)
    
    def get_meme_suggestions(self, topic):
        """Get meme template suggestions for a topic"""
        suggestions = []
        
        # Analyze topic and suggest appropriate templates
        topic_lower = topic.lower()
        
        if any(word in topic_lower for word in ['work', 'job', 'office', 'meeting']):
            suggestions.extend(['distracted boyfriend', 'this is fine', 'first world problems'])
        elif any(word in topic_lower for word in ['ai', 'tech', 'programming', 'coding']):
            suggestions.extend(['expanding brain', 'drake pointing', 'change my mind'])
        elif any(word in topic_lower for word in ['money', 'crypto', 'investment', 'finance']):
            suggestions.extend(['stonks', 'drake pointing', 'two buttons'])
        elif any(word in topic_lower for word in ['relationship', 'dating', 'love']):
            suggestions.extend(['distracted boyfriend', 'woman yelling at cat', 'two buttons'])
        else:
            suggestions = random.sample(self.meme_templates, 3)
        
        return suggestions

# Test the generator
if __name__ == "__main__":
    generator = MemeGenerator()
    
    # Test caption generation
    topic = "AI taking over the world"
    caption = generator.generate_caption(topic)
    print(f"Topic: {topic}")
    print(f"Caption: {caption}")
    
    # Test image generation
    img = generator.create_meme_image(topic, caption)
    img.save("test_meme.png")
    print("Test meme saved as test_meme.png")
