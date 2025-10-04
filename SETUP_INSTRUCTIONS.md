# 🤖 VIBEATHON Chatbot - Quick Setup Guide

**Get your AI chatbot running in 2 minutes!** ⚡

## 🎯 What You Need

- **Python 3.8 or newer** ([Download here](https://www.python.org/downloads/))
- **Internet connection** (for first-time AI model download)

## 🚀 Quick Setup

### Prerequisites
- **Python 3.8 or higher** ([Download here](https://www.python.org/downloads/))
- **pip** (comes with Python)

### Installation Steps

1. **Extract the project** to a folder on your computer

2. **Open Command Prompt or PowerShell** and navigate to the project folder:
   ```bash
   cd "path/to/vibethon bot"
   ```

3. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```
   *This will download Flask, AI models, and other dependencies (~500MB first time)*

4. **Start the chatbot**:
   ```bash
   python app.py
   ```

5. **Wait for startup** - The first run takes 1-2 minutes to download AI models

6. **Open your browser** and visit:
   ```
   http://localhost:5000
   ```

7. **Start chatting!** 🎉

## 🎯 Features

✨ **Beautiful cyberpunk UI** with animations and sound effects  
🤖 **Advanced AI responses** with intent recognition  
📊 **Smart analytics** showing confidence scores  
🎨 **Responsive design** works on desktop and mobile  
🔊 **Sound feedback** for immersive experience  

## 📚 Usage Tips

- Ask about **events, registration, membership, collaborations**
- The bot understands natural language and context
- Check the confidence score to see how sure the AI is
- Try different ways of asking the same question

## 🛠 Troubleshooting

### "Module not found" error:
```bash
pip install -r requirements.txt
```

### "Port already in use" error:
The app will automatically find another port and tell you the new URL.

### Python version issues:
Check your Python version:
```bash
python --version
```
You need Python 3.8 or higher.

### Still having issues?
1. Try `python3` instead of `python`
2. Make sure you're in the correct folder
3. Check that all files extracted properly

## 🎮 Demo Queries

Try these sample questions:
- "Hello, how are you?"
- "How can I join CDSC?"
- "Tell me about upcoming events"
- "What are the registration requirements?"
- "How do I contact you?"

## 🔧 Customization

### Adding New Responses:
Edit `intents.json` to add new questions and answers, then restart the app.

### Changing the UI:
The frontend code is in the `build/` folder (advanced users only).

## 📞 Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Make sure all prerequisites are installed
3. Verify you're running the correct Python version

---

**Enjoy your VIBEATHON AI Chatbot!** 🚀✨