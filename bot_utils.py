import requests
import json
import os
from typing import Optional, Dict, List
from dotenv import load_dotenv

load_dotenv()

class OllamaClient:
    """Client for interacting with Ollama LLM API."""
    
    def __init__(self):
        self.api_url = os.getenv("OLLAMA_API_URL", "http://localhost:11434")
        self.model = os.getenv("OLLAMA_MODEL", "mistral")
    
    def chat(self, messages: List[Dict[str, str]], system_prompt: Optional[str] = None) -> str:
        """
        Send a chat request to Ollama and get a response.
        
        Args:
            messages: List of message dicts with 'role' and 'content'
            system_prompt: Optional system prompt to guide the model
            
        Returns:
            Model response as string
        """
        try:
            # Prepare the request
            full_messages = messages
            if system_prompt:
                full_messages = [{"role": "system", "content": system_prompt}] + messages
            
            response = requests.post(
                f"{self.api_url}/api/chat",
                json={
                    "model": self.model,
                    "messages": full_messages,
                    "stream": False
                },
                timeout=300
            )
            response.raise_for_status()
            
            result = response.json()
            return result.get("message", {}).get("content", "No response received")
        
        except requests.exceptions.ConnectionError:
            return "Error: Unable to connect to Ollama. Make sure Ollama is running on " + self.api_url
        except Exception as e:
            return f"Error: {str(e)}"
    
    def is_available(self) -> bool:
        """Check if Ollama service is available."""
        try:
            response = requests.get(f"{self.api_url}/api/tags", timeout=5)
            return response.status_code == 200
        except:
            return False


class ChatHistory:
    """Manage chat history with SQLite."""
    
    def __init__(self, db_path: str = "chat_history.db"):
        import sqlite3
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.init_db()
    
    def init_db(self):
        """Initialize the database."""
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chat_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.conn.commit()
    
    def add_message(self, role: str, content: str):
        """Add a message to history."""
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO chat_messages (role, content) VALUES (?, ?)",
            (role, content)
        )
        self.conn.commit()
    
    def get_messages(self, limit: int = 50) -> List[Dict[str, str]]:
        """Retrieve messages from history."""
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT role, content FROM chat_messages ORDER BY id DESC LIMIT ?",
            (limit,)
        )
        messages = [{"role": row[0], "content": row[1]} for row in reversed(cursor.fetchall())]
        return messages
    
    def clear_history(self):
        """Clear all chat history."""
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM chat_messages")
        self.conn.commit()
