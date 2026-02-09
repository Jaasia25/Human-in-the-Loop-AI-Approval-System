# Using Open-Source Models

The system now supports three options for AI agents:

## Option 1: Simulated Agent (DEFAULT - No Setup Needed) ✅

**Best for testing and understanding the system**

This is already configured and will work immediately. No LLM needed!

```bash
# Just run it - no setup required!
python approval_api.py
python simple_example.py
```

The simulated agent will extract sample data for demonstration purposes.

---

## Option 2: Ollama (Local Open-Source LLM) 🦙

**Best for: Privacy, offline use, no API costs**

### Setup Ollama:

1. **Download Ollama:**
   - Windows: https://ollama.ai/download/windows
   - Mac: https://ollama.ai/download/mac
   - Linux: `curl -fsSL https://ollama.ai/install.sh | sh`

2. **Install a model:**
   ```bash
   ollama pull llama2
   # or
   ollama pull mistral
   # or
   ollama pull phi
   ```

3. **Start Ollama:**
   ```bash
   ollama serve
   ```
   (This should start automatically on install)

4. **Edit agentic_approval_system.py:**
   ```python
   # Find this section around line 153:
   
   # Option 1: Simulated (No LLM needed - BEST FOR TESTING)
   # Agent = SimulatedAgent  # ← Comment this out
   
   # Option 2: Ollama (Uncomment if you have Ollama running locally)
   Agent = OllamaAgent  # ← Uncomment this
   
   # Option 3: Hugging Face (Uncomment and add API key)
   # Agent = HuggingFaceAgent
   ```

5. **Run the system:**
   ```bash
   python approval_api.py
   python simple_example.py
   ```

Now it will use your local Ollama model for real AI extraction!

---

## Option 3: Hugging Face (Cloud API) 🤗

**Best for: Quick setup, no local installation**

### Setup Hugging Face:

1. **Get API Key:**
   - Go to https://huggingface.co/settings/tokens
   - Create a new token (read access)
   - Copy the token

2. **Set environment variable:**
   
   **Windows PowerShell:**
   ```powershell
   $env:HUGGINGFACE_API_KEY = "hf_your_token_here"
   ```
   
   **Windows CMD:**
   ```cmd
   set HUGGINGFACE_API_KEY=hf_your_token_here
   ```
   
   **Linux/Mac:**
   ```bash
   export HUGGINGFACE_API_KEY=hf_your_token_here
   ```

3. **Edit agentic_approval_system.py:**
   ```python
   # Find this section around line 153:
   
   # Option 1: Simulated (No LLM needed - BEST FOR TESTING)
   # Agent = SimulatedAgent  # ← Comment this out
   
   # Option 2: Ollama (Uncomment if you have Ollama running locally)
   # Agent = OllamaAgent
   
   # Option 3: Hugging Face (Uncomment and add API key)
   Agent = HuggingFaceAgent  # ← Uncomment this
   ```

4. **Modify the agent creation** (around line 165):
   ```python
   import os
   
   extraction_agent = Agent(
       name="DataExtractor",
       model="mistralai/Mistral-7B-Instruct-v0.2",
       instruction="Extract data from documents and return as JSON",
       api_key=os.environ.get("HUGGINGFACE_API_KEY")  # Add this line
   )
   ```

5. **Run the system:**
   ```bash
   python approval_api.py
   python simple_example.py
   ```

---

## Comparison

| Option | Pros | Cons | Setup Time |
|--------|------|------|------------|
| **Simulated** | ✅ No setup<br>✅ Fast<br>✅ Always works | ❌ Not real AI | 0 min |
| **Ollama** | ✅ Free<br>✅ Private<br>✅ Offline<br>✅ Real AI | ❌ Requires download (4GB+)<br>❌ Needs GPU for speed | 5-10 min |
| **Hugging Face** | ✅ Easy setup<br>✅ Real AI<br>✅ No installation | ❌ Needs internet<br>❌ Rate limited (free tier) | 2 min |

---

## Recommended Path

1. **Start with Simulated** - Understand how the system works
2. **Then try Ollama** - If you want real AI locally
3. **Or use Hugging Face** - If you want quick real AI without installation

---

## Testing Each Option

### Test Simulated:
```bash
python simple_example.py
# Should work immediately
```

### Test Ollama:
```bash
# First, make sure Ollama is running:
ollama list  # Should show installed models

# Then run:
python simple_example.py
# Should use real Llama2/Mistral for extraction
```

### Test Hugging Face:
```bash
# First, verify API key:
echo $env:HUGGINGFACE_API_KEY  # Windows PowerShell
echo $HUGGINGFACE_API_KEY      # Linux/Mac

# Then run:
python simple_example.py
# Should call HuggingFace API for extraction
```

---

## Troubleshooting

### Ollama Issues:

**Problem:** "Ollama not available"
```bash
# Check if Ollama is running:
curl http://localhost:11434

# If not running:
ollama serve
```

**Problem:** Model not found
```bash
# List installed models:
ollama list

# Pull the model:
ollama pull llama2
```

### Hugging Face Issues:

**Problem:** "API key not configured"
```bash
# Check environment variable:
echo $env:HUGGINGFACE_API_KEY  # Should show your key

# If empty, set it again
```

**Problem:** Rate limit errors
- Free tier has limits
- Wait a few minutes between requests
- Or upgrade to paid tier

---

## Current Configuration

The system is currently set to: **Simulated Agent** (no LLM needed)

To change it, edit the line in `agentic_approval_system.py`:
```python
Agent = SimulatedAgent  # Current
# Agent = OllamaAgent   # For Ollama
# Agent = HuggingFaceAgent  # For Hugging Face
```

That's it! Start with the simulated version and upgrade when you're ready.
