"""
Text to Speech with Python
Based on the article from amanxai.com

This script:
1. Fetches an article from a URL
2. Extracts and processes the text
3. Converts it to speech using Google Text-to-Speech
4. Saves as MP3 and plays it

Requirements:
pip install newspaper3k
pip install gtts
pip install nltk
pip install lxml_html_clean
"""

# Import the libraries
from newspaper import Article
import nltk
from gtts import gTTS
import os
import sys

def download_nltk_data():
    """Download required NLTK data if not already present"""
    try:
        nltk.data.find('tokenizers/punkt')
        print("✓ NLTK punkt already downloaded")
    except LookupError:
        print("Downloading NLTK punkt...")
        nltk.download('punkt')
        print("✓ NLTK punkt downloaded successfully")

def fetch_and_process_article(url):
    """Fetch article from URL and process it"""
    print(f"\nFetching article from: {url}")
    
    # Get the article
    article = Article(url)
    
    # Download and parse the article
    print("Downloading article...")
    article.download()
    
    print("Parsing article...")
    article.parse()
    
    # Apply Natural Language Processing
    print("Applying NLP...")
    article.nlp()
    
    return article

def text_to_speech(text, output_filename='read_article.mp3', language='en', slow=False):
    """Convert text to speech and save as MP3"""
    print(f"\nConverting text to speech...")
    print(f"Text length: {len(text)} characters")
    
    # Create gTTS object
    myobj = gTTS(text=text, lang=language, slow=slow)
    
    # Save to MP3 file
    print(f"Saving audio to: {output_filename}")
    myobj.save(output_filename)
    
    return output_filename

def play_audio(filename):
    """Play the audio file based on operating system"""
    print(f"\nPlaying audio: {filename}")
    
    # Detect operating system and use appropriate command
    if sys.platform == "win32":
        # Windows
        os.system(f"start {filename}")
    elif sys.platform == "darwin":
        # macOS
        os.system(f"open {filename}")
    else:
        # Linux
        os.system(f"xdg-open {filename}")

def main():
    """Main function to run the text-to-speech program"""
    print("=" * 60)
    print("TEXT TO SPEECH CONVERTER")
    print("=" * 60)
    
    # Download NLTK data if needed
    download_nltk_data()
    
    # Option to use custom URL or default
    print("\nChoose an option:")
    print("1. Use default article URL")
    print("2. Enter custom URL")
    print("3. Enter custom text directly")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    text_to_convert = ""
    
    if choice == "1":
        # Default article URL
        url = 'https://hackernoon.com/future-of-python-language-bright-or-dull-uv41u3xwx'
        try:
            article = fetch_and_process_article(url)
            text_to_convert = article.text
            print(f"\nArticle Title: {article.title}")
            print(f"Article Summary: {article.summary[:200]}...")
        except Exception as e:
            print(f"Error fetching article: {e}")
            return
            
    elif choice == "2":
        # Custom URL
        url = input("\nEnter article URL: ").strip()
        try:
            article = fetch_and_process_article(url)
            text_to_convert = article.text
            print(f"\nArticle Title: {article.title}")
        except Exception as e:
            print(f"Error fetching article: {e}")
            return
            
    elif choice == "3":
        # Direct text input
        print("\nEnter your text (press Enter twice to finish):")
        lines = []
        while True:
            line = input()
            if line == "" and lines and lines[-1] == "":
                break
            lines.append(line)
        text_to_convert = "\n".join(lines[:-1])  # Remove last empty line
        
    else:
        print("Invalid choice!")
        return
    
    if not text_to_convert.strip():
        print("No text to convert!")
        return
    
    # Convert text to speech
    # Language options: 'en' (English), 'es' (Spanish), 'fr' (French), 
    # 'de' (German), 'pt' (Portuguese), 'hi' (Hindi), etc.
    language = 'en'  # Change this for different languages
    
    try:
        output_file = text_to_speech(
            text=text_to_convert,
            output_filename='read_article.mp3',
            language=language,
            slow=False  # Set to True for slower speech
        )
        
        print(f"✓ Audio file created successfully: {output_file}")
        
        # Ask if user wants to play the audio
        play_choice = input("\nDo you want to play the audio now? (y/n): ").strip().lower()
        if play_choice == 'y':
            play_audio(output_file)
        else:
            print(f"\nYou can play the audio file later: {output_file}")
            
    except Exception as e:
        print(f"Error converting text to speech: {e}")

if __name__ == "__main__":
    main()
