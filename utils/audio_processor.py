"""
Audio Processor - Handle voice recording and waveform generation
"""

import speech_recognition as sr
import numpy as np
from pathlib import Path
from typing import List, Dict, Optional

# Try to import librosa, but don't fail if it's not available
try:
    import librosa
    LIBROSA_AVAILABLE = True
except ImportError:
    LIBROSA_AVAILABLE = False
    print("Warning: librosa not available. Waveform features will be limited.")


class AudioProcessor:
    """Process audio files for speech-to-text and waveform visualization"""
    
    def __init__(self):
        self.recognizer = sr.Recognizer()
    
    def speech_to_text(self, audio_path: Path) -> str:
        """
        Convert speech audio to text
        
        Args:
            audio_path: Path to audio file
            
        Returns:
            Transcribed text
        """
        try:
            print(f"🔍 Checking audio file: {audio_path}")
            print(f"   File exists: {audio_path.exists()}")
            if audio_path.exists():
                print(f"   File size: {audio_path.stat().st_size} bytes")
            
            # First, try loading directly (works for WAV files)
            try:
                print("🎤 Attempting direct speech recognition...")
                with sr.AudioFile(str(audio_path)) as source:
                    audio_data = self.recognizer.record(source)
                    text = self.recognizer.recognize_google(audio_data)
                    print(f"✅ Transcription successful: '{text}'")
                    return text
            except Exception as direct_error:
                print(f"⚠️ Direct recognition failed: {direct_error}")
                print("🔄 Trying format conversion with pydub...")
                
                # Try to convert using pydub
                try:
                    from pydub import AudioSegment
                    import io
                    
                    # Load the audio file (handles various formats)
                    print("🎵 Loading audio file...")
                    audio = AudioSegment.from_file(str(audio_path))
                    
                    # Export as WAV format in memory
                    wav_io = io.BytesIO()
                    audio.export(wav_io, format='wav')
                    wav_io.seek(0)
                    
                    print("🎤 Converting speech to text...")
                    with sr.AudioFile(wav_io) as source:
                        audio_data = self.recognizer.record(source)
                        text = self.recognizer.recognize_google(audio_data)
                        print(f"✅ Transcription successful: '{text}'")
                        return text
                except Exception as pydub_error:
                    print(f"❌ Pydub conversion also failed: {pydub_error}")
                    raise direct_error  # Raise the original error
                
        except sr.UnknownValueError:
            print("❌ Could not understand audio")
            return ""
        except sr.RequestError as e:
            print(f"❌ Could not request results; {e}")
            return ""
        except Exception as e:
            print(f"❌ Error processing audio: {e}")
            import traceback
            traceback.print_exc()
            return ""
    
    def generate_waveform_data(
        self,
        audio_path: Path,
        num_points: int = 200
    ) -> List[float]:
        """
        Generate waveform data for visualization
        
        Args:
            audio_path: Path to audio file
            num_points: Number of data points to generate
            
        Returns:
            List of amplitude values
        """
        if not LIBROSA_AVAILABLE:
            print("Librosa not available, returning placeholder waveform")
            # Return a nice-looking sine wave as placeholder
            return [0.5 + 0.3 * np.sin(i * 0.1) for i in range(num_points)]
        
        try:
            # Load audio file
            y, sr_rate = librosa.load(str(audio_path), sr=None)
            
            # Calculate RMS energy for smoother visualization
            hop_length = len(y) // num_points
            if hop_length < 1:
                hop_length = 1
            
            rms = librosa.feature.rms(y=y, hop_length=hop_length)[0]
            
            # Normalize to 0-1 range
            if len(rms) > 0:
                rms = rms / np.max(rms) if np.max(rms) > 0 else rms
            
            # Ensure we have exactly num_points
            if len(rms) > num_points:
                rms = rms[:num_points]
            elif len(rms) < num_points:
                rms = np.pad(rms, (0, num_points - len(rms)), mode='constant')
            
            return rms.tolist()
        
        except Exception as e:
            print(f"Error generating waveform: {e}")
            # Return default waveform
            return [0.5] * num_points
    
    def get_audio_features(self, audio_path: Path) -> Dict:
        """
        Extract audio features for artistic visualization
        
        Args:
            audio_path: Path to audio file
            
        Returns:
            Dictionary with audio features
        """
        if not LIBROSA_AVAILABLE:
            print("Librosa not available, returning default audio features")
            return {
                'tempo': 120.0,
                'spectral_centroid': 1000.0,
                'spectral_rolloff': 2000.0,
                'zero_crossing_rate': 0.1,
                'duration': 0.0
            }
        
        try:
            y, sr_rate = librosa.load(str(audio_path), sr=None)
            
            # Extract features
            tempo, _ = librosa.beat.beat_track(y=y, sr=sr_rate)
            spectral_centroid = np.mean(librosa.feature.spectral_centroid(y=y, sr=sr_rate))
            spectral_rolloff = np.mean(librosa.feature.spectral_rolloff(y=y, sr=sr_rate))
            zero_crossing_rate = np.mean(librosa.feature.zero_crossing_rate(y))
            
            return {
                'tempo': float(tempo),
                'spectral_centroid': float(spectral_centroid),
                'spectral_rolloff': float(spectral_rolloff),
                'zero_crossing_rate': float(zero_crossing_rate),
                'duration': len(y) / sr_rate
            }
        
        except Exception as e:
            print(f"Error extracting audio features: {e}")
            return {
                'tempo': 120.0,
                'spectral_centroid': 1000.0,
                'spectral_rolloff': 2000.0,
                'zero_crossing_rate': 0.1,
                'duration': 0.0
            }
