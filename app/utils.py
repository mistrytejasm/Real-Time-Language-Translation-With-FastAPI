import os
from groq import Groq
from dotenv import load_dotenv
from typing import List, Dict
# Import our in-memory storage instead of database
from app.storage import get_storage

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def perform_translation(task_id: int, text: str, languages: List[str]):
    """
    Background task that performs translation using Groq.
    Now uses in-memory storage instead of database.
    """
    translations = {}
    
    # Get storage instance (replaces database session)
    storage = get_storage()
    
    try:
        # Translate to each requested language
        for language in languages:
            try:
                chat_completion = client.chat.completions.create(
                    messages=[
                        {
                            "role": "system",
                            "content": f"You are a helpful assistant that translates text into {language}. Only return the translation, nothing else."
                        },
                        {
                            "role": "user",
                            "content": f"Translate this text to {language}: {text}"
                        }
                    ],
                    model="gemma2-9b-it",
                    temperature=0.1
                )
                
                translation = chat_completion.choices[0].message.content.strip()
                translations[language] = translation
                
            except Exception as e:
                translations[language] = f"Translation error: {str(e)}"
        
        # Update storage with completed translations (replaces database update)
        storage.update_task(task_id, translations)
        
    except Exception as e:
        print(f"Translation task {task_id} failed: {e}")
