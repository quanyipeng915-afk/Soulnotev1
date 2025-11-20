"""
Emotion Analyzer - Main emotion analysis logic
"""

from datetime import datetime
from typing import Dict
from models.lmstudio_client import LMStudioClient


class EmotionAnalyzer:
    """Analyzes emotions from text using LM Studio"""
    
    def __init__(self, lm_client: LMStudioClient):
        self.lm_client = lm_client
    
    def analyze_text(self, text: str) -> Dict:
        """
        Analyze emotions in text
        
        Args:
            text: Input text to analyze
            
        Returns:
            Dictionary with emotion analysis results
        """
        # Get emotion analysis from LM Studio
        emotion_data = self.lm_client.analyze_emotions(text)
        
        return {
            'primary_emotion': emotion_data.get('primary_emotion', 'neutral'),
            'emotions': emotion_data.get('emotions', {}),
            'intensity': emotion_data.get('intensity', 'medium'),
            'sentiment': emotion_data.get('sentiment', 'neutral'),
            'timestamp': datetime.now().isoformat()
        }
    
    def generate_philosophical_note(
        self,
        primary_emotion: str,
        emotions: Dict[str, float]
    ) -> str:
        """
        Generate philosophical note based on emotions
        
        Args:
            primary_emotion: Primary detected emotion
            emotions: Dictionary of all emotions
            
        Returns:
            Philosophical note as string
        """
        return self.lm_client.generate_philosophical_note(
            primary_emotion=primary_emotion,
            emotions=emotions
        )
