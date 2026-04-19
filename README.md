📚 PDF to Audiobook Converter 🎧

A Python-based project that converts PDF files into audiobooks using text extraction and text-to-speech (TTS). Built with a clean, modular architecture using Factory Pattern + Pipeline Design.

🚀 Features
📄 Extract text from PDF files
✂️ Split text into manageable chunks
🎤 Convert text to speech using offline TTS
🏗️ Modular architecture (Pipeline + Factory Pattern)
🔌 Easily extendable for cloud TTS (AWS / Google)
💾 Generates audiobook as .wav file
🧠 Project Architecture
```text
pdf-audiobook/
│
├── main.py
├── config.py
│
├── pipeline/
│   ├── extractor.py
│   ├── processor.py
│   └── pipeline.py
│
├── tts/
│   ├── base.py
│   ├── local_tts.py
│   ├── aws_polly.py (future)
│   └── google_tts.py (future)
│
├── factory/
   └── tts_factory.py
```   
⚙️ How It Works
PDF File → Text Extraction → Text Chunking → TTS Engine → WAV Audiobook
Step-by-step flow:
Extract text from PDF
Clean and split text into chunks
Select TTS engine via Factory Pattern
Convert text into speech
Save output as audiobook (.wav)

🛠️ Tech Stack
Python 3.x
PyPDF2 (PDF parsing)
pyttsx3 (offline text-to-speech)

📦 Installation
1. Clone repository
git clone  https://github.com/Satyajeet-Banerjee/pdf-audiobook
cd pdf-audiobook

2. Create virtual environment
python -m venv .venv

3. Activate environment
Windows:
.venv\Scripts\activate

4. Install dependencies
pip install PyPDF2 pyttsx3
▶️ Usage

Run the project:

python main.py

Enter PDF file path when prompted:

Enter PDF path: your_file.pdf

Output:

audiobook.wav
🎧 Example Output

The system generates a complete audiobook in .wav format that can be played using:

Windows Media Player
VLC Player
Any audio player
🧩 Design Patterns Used
🏭 Factory Pattern

Used to select different TTS engines dynamically.

🎭 Strategy Pattern

Each TTS engine is interchangeable (Local / AWS / Google).

🔄 Pipeline Pattern

Clean step-by-step processing flow:

Extract → Process → Convert → Output
🚀 Future Improvements
🔊 Add MP3 export support
☁️ Integrate AWS Polly / Google Cloud TTS
📚 Add chapter-wise audiobook generation
🌐 Build Flask web interface
📱 Add drag-and-drop UI

⚠️ Limitations
Output is currently in .wav format only
Offline voice is robotic (pyttsx3)
Scanned PDFs require OCR (not yet supported)

👨‍💻 Author

Built as a learning project to understand:

File processing
APIs and architecture design
Design patterns in Python
Real-world system structuring
⭐ If you like this project

Give it a star ⭐ on GitHub and feel free to contribute improvements!
