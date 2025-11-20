# Soulnote - Emotional Journaling Tool

An AI-powered emotional journaling tool that analyzes emotions from voice or text input, generates artistic visual posters with sonic graphics, and creates philosophical notes related to detected emotions.

## Features

- 🎤 **Voice Recording**: Record your thoughts and feelings via voice
- ✍️ **Text Input**: Write your journal entries
- 🧠 **AI Emotion Analysis**: Powered by local LLM (LM Studio)
- 🎨 **Artistic Posters**: Generate beautiful visualizations with waveform graphics
- 📖 **Philosophical Reflections**: Get profound notes based on your emotions
- 📱 **Social Sharing**: Export as cards for Instagram, Twitter/X, and more

## Tech Stack

- **Backend**: Python 3.8+ with Flask
- **AI**: LM Studio (local LLM server)
- **Audio**: SpeechRecognition, Librosa, PyDub
- **Graphics**: Pillow, Matplotlib
- **Frontend**: HTML, CSS, JavaScript

## Prerequisites

1. **Python 3.8 or higher**
2. **LM Studio** - Download from [lmstudio.ai](https://lmstudio.ai)
3. **Git** (for cloning the repository)

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Soulnote
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:
- **Windows**: `venv\Scripts\activate`
- **macOS/Linux**: `source venv/bin/activate`

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up LM Studio

1. Download and install [LM Studio](https://lmstudio.ai)
2. Download a language model (recommended: Llama 2 7B or similar)
3. Start the LM Studio local server:
   - Open LM Studio
   - Load your chosen model
   - Go to "Local Server" tab
   - Click "Start Server" (default port: 1234)

## Project Structure

```
Soulnote/
├── backend/
│   └── app.py              # Flask API server
├── models/
│   ├── emotion_analyzer.py # Emotion analysis logic
│   └── lmstudio_client.py  # LM Studio API client
├── utils/
│   ├── audio_processor.py  # Audio processing & speech-to-text
│   ├── poster_generator.py # Poster creation
│   └── card_exporter.py    # Social media export
├── frontend/
│   └── index.html          # Main web interface
├── static/
│   ├── css/
│   │   └── style.css       # Styles
│   └── js/
│       └── app.js          # Frontend JavaScript
├── uploads/                # Temporary audio uploads
├── output/                 # Generated posters
├── requirements.txt        # Python dependencies
└── README.md
```

## Running the Application

### 1. Start LM Studio Server

Make sure LM Studio is running with the local server active on `http://localhost:1234`

### 2. Start the Backend Server

```bash
python backend/app.py
```

The server will start on `http://localhost:5000`

### 3. Open the Frontend

Open `frontend/index.html` in your web browser, or serve it using:

```bash
# Simple Python HTTP server
cd frontend
python -m http.server 8000
```

Then navigate to `http://localhost:8000`

## Usage

### Voice Journaling

1. Click the "Voice Recording" tab
2. Click "Start Recording" and speak your thoughts
3. Click "Stop Recording" when done
4. Click "Analyze Emotions"
5. View your emotional analysis and generated poster
6. Export to your preferred social media format

### Text Journaling

1. Click the "Text Input" tab
2. Type your journal entry
3. Click "Analyze Emotions"
4. View your emotional analysis and generated poster
5. Export to your preferred social media format

## API Endpoints

- `GET /api/health` - Health check
- `POST /api/analyze/text` - Analyze emotions from text
- `POST /api/analyze/voice` - Analyze emotions from voice recording
- `POST /api/generate/poster` - Generate artistic poster
- `POST /api/export/card` - Export as social media card
- `GET /api/output/<filename>` - Serve generated files

## Dependencies

### Python Packages

- Flask - Web framework
- flask-cors - CORS support
- requests - HTTP client for LM Studio
- SpeechRecognition - Speech-to-text
- librosa - Audio analysis
- numpy - Numerical computing
- Pillow - Image processing
- pydub - Audio manipulation

See `requirements.txt` for complete list with versions.

## Configuration

### LM Studio Configuration

The default LM Studio endpoint is `http://localhost:1234/v1`. To change this, edit `models/lmstudio_client.py`:

```python
def __init__(self, base_url: str = "http://localhost:1234/v1"):
```

### Server Port

To change the backend port, edit `backend/app.py`:

```python
app.run(debug=True, host='0.0.0.0', port=5000)  # Change port here
```

## Troubleshooting

### LM Studio Connection Issues

- Ensure LM Studio local server is running
- Check that the port is 1234 (default)
- Verify firewall isn't blocking the connection

### Audio Recording Issues

- Grant microphone permissions in your browser
- Check browser console for errors
- Try a different browser (Chrome/Edge recommended)

### Speech Recognition Errors

- Requires internet connection for Google Speech Recognition
- Speak clearly and avoid background noise
- Check microphone quality

### Import Errors

- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Activate your virtual environment
- Try upgrading pip: `pip install --upgrade pip`

## Development

### Adding New Emotions

Edit the `EMOTION_COLORS` dictionary in `utils/poster_generator.py`:

```python
EMOTION_COLORS = {
    'new_emotion': (hue, saturation, value),  # HSV format
    # ...
}
```

### Customizing Poster Design

Modify the `PosterGenerator` class in `utils/poster_generator.py` to change:
- Dimensions
- Colors
- Layout
- Artistic elements

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - see LICENSE file for details

## Acknowledgments

- LM Studio for local LLM capabilities
- OpenAI for inspiration
- The open-source community

## Support

For issues and questions:
- Open an issue on GitHub
- Check existing issues for solutions

---

Made with ❤️ for emotional well-being by polyu students
