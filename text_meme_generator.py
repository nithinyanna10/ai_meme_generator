"""
Text-Based Meme Generator
Generates text memes using popular templates and ChatGPT
"""

import openai
import random
import json
from datetime import datetime

class TextMemeGenerator:
    def __init__(self):
        # Initialize OpenAI API
        openai.api_key = "sk-abcd1234abcd1234abcd1234abcd1234abcd1234"
        
        # Popular meme templates with their structures
        self.meme_templates = {
            "drake_pointing": {
                "name": "Drake Pointing",
                "structure": "👆 {bad_thing}\n👆 {good_thing}",
                "description": "Drake rejecting something and approving something else"
            },
            "distracted_boyfriend": {
                "name": "Distracted Boyfriend", 
                "structure": "😍 {current_thing} → 😍 {new_thing} ← 😡 {jealous_thing}",
                "description": "Someone being distracted by something new"
            },
            "woman_yelling_at_cat": {
                "name": "Woman Yelling at Cat",
                "structure": "😡 {angry_person}: {angry_thing}\n😺 {cat}: {cat_response}",
                "description": "Angry person vs calm cat"
            },
            "two_buttons": {
                "name": "Two Buttons",
                "structure": "🔴 {button1}\n🔵 {button2}\n😰 Me: {dilemma}",
                "description": "Impossible choice between two options"
            },
            "change_my_mind": {
                "name": "Change My Mind",
                "structure": "☕ {opinion}\nChange my mind",
                "description": "Controversial opinion with coffee"
            },
            "this_is_fine": {
                "name": "This is Fine",
                "structure": "🔥 {situation}\n😌 This is fine",
                "description": "Everything is burning but staying calm"
            },
            "expanding_brain": {
                "name": "Expanding Brain",
                "structure": "🧠 {level1}\n🧠🧠 {level2}\n🧠🧠🧠 {level3}\n🧠🧠🧠🧠 {level4}",
                "description": "Progressive levels of understanding"
            },
            "stonks": {
                "name": "Stonks",
                "structure": "📈 {investment}\n💰 {result}\n😎 Stonks",
                "description": "Questionable investment decisions"
            },
            "willy_wonka": {
                "name": "Willy Wonka",
                "structure": "😏 Tell me more about {topic}\n🤔 {sarcastic_comment}",
                "description": "Sarcastic response to something obvious"
            },
            "first_world_problems": {
                "name": "First World Problems",
                "structure": "😭 {first_world_problem}\n🌍 {real_problem}",
                "description": "Trivial problems vs real issues"
            }
        }
    
    def generate_meme_captions(self, topic, num_options=3):
        """Generate multiple meme caption options for a topic"""
        try:
            client = openai.OpenAI(api_key=openai.api_key)
            
            # Get random meme templates
            selected_templates = random.sample(list(self.meme_templates.keys()), num_options)
            meme_options = []
            
            for template_key in selected_templates:
                template = self.meme_templates[template_key]
                
                # Generate content for this template
                prompt = f"""
                Create a funny meme using the "{template['name']}" format about: {topic}
                
                Template structure: {template['structure']}
                Description: {template['description']}
                
                Fill in the placeholders with funny, relatable content about {topic}.
                Keep it short, punchy, and viral-worthy.
                Return only the filled template, no explanations.
                """
                
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are a viral meme creator. Create funny, relatable memes that people will want to share."},
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=100,
                    temperature=0.8
                )
                
                caption = response.choices[0].message.content.strip()
                
                meme_options.append({
                    "id": f"{template_key}_{datetime.now().strftime('%H%M%S')}",
                    "template": template['name'],
                    "caption": caption,
                    "votes": 0,
                    "topic": topic,
                    "created_at": datetime.now().isoformat()
                })
            
            return meme_options
            
        except Exception as e:
            print(f"ChatGPT API error: {e}")
            # Fallback to template-based generation
            return self._generate_fallback_memes(topic, num_options)
    
    def _generate_fallback_memes(self, topic, num_options):
        """Fallback meme generation without ChatGPT - Much funnier!"""
        selected_templates = random.sample(list(self.meme_templates.keys()), num_options)
        meme_options = []
        
        # Extract key words from topic for better memes
        topic_words = topic.lower().split()
        main_word = topic_words[0] if topic_words else topic
        
        for template_key in selected_templates:
            template = self.meme_templates[template_key]
            
            # Much better, funnier template filling
            if template_key == "drake_pointing":
                caption = f"👆 Understanding {main_word}\n👆 Actually understanding {main_word}"
            elif template_key == "distracted_boyfriend":
                caption = f"😍 My old way → 😍 {main_word} ← 😡 My brain"
            elif template_key == "woman_yelling_at_cat":
                caption = f"😡 Me: {main_word} is so complicated!\n😺 {main_word}: *exists peacefully*"
            elif template_key == "two_buttons":
                caption = f"🔴 Learn {main_word} properly\n🔵 Pretend I know {main_word}\n😰 Me: *clicks both*"
            elif template_key == "change_my_mind":
                caption = f"☕ {main_word} is overrated\nChange my mind"
            elif template_key == "this_is_fine":
                caption = f"🔥 Everything is {main_word} now\n😌 This is fine"
            elif template_key == "expanding_brain":
                caption = f"🧠 Basic {main_word}\n🧠🧠 Advanced {main_word}\n🧠🧠🧠 {main_word} expert\n🧠🧠🧠🧠 {main_word} god"
            elif template_key == "stonks":
                caption = f"📈 Investing in {main_word}\n💰 Big losses\n😎 Stonks"
            elif template_key == "willy_wonka":
                caption = f"😏 Tell me more about {main_word}\n🤔 *sips tea smugly*"
            elif template_key == "first_world_problems":
                caption = f"😭 {main_word} problems\n🌍 Real problems: *exist*"
            else:
                caption = f"🤔 {main_word} be like: {template['structure']}"
            
            meme_options.append({
                "id": f"{template_key}_{datetime.now().strftime('%H%M%S')}",
                "template": template['name'],
                "caption": caption,
                "votes": 0,
                "topic": topic,
                "created_at": datetime.now().isoformat()
            })
        
        return meme_options
    
    def get_meme_template_info(self, template_key):
        """Get information about a specific meme template"""
        return self.meme_templates.get(template_key, None)
    
    def get_all_templates(self):
        """Get all available meme templates"""
        return self.meme_templates
    
    def vote_on_meme(self, meme_id, vote_type="upvote"):
        """Vote on a meme (placeholder for future implementation)"""
        # This would be implemented with a database in a real app
        return {"status": "success", "message": f"Voted {vote_type} on meme {meme_id}"}

# Test the generator
if __name__ == "__main__":
    generator = TextMemeGenerator()
    
    print("🎭 Testing Text Meme Generator...")
    topic = "AI taking over the world"
    memes = generator.generate_meme_captions(topic, 3)
    
    print(f"\nTopic: {topic}")
    print("=" * 50)
    
    for i, meme in enumerate(memes, 1):
        print(f"\n{i}. {meme['template']} Meme:")
        print(meme['caption'])
        print(f"   ID: {meme['id']}")
        print("-" * 30)
