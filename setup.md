# Setup Guide: Offline Customer Support Chatbot with Ollama and Llama 3.2

This guide provides step-by-step instructions for setting up and running the Chic Boutique customer support chatbot.

## Prerequisites

- **Operating System:** Windows, macOS, or Linux
- **Hardware:** Minimum 4GB RAM (8GB+ recommended for optimal performance)
- **Disk Space:** ~3GB free space for the model download and installation
- **Python:** Python 3.7 or higher
- **Internet Connection:** Required for initial setup and model download only

## Step 1: Install Ollama

### Windows

1. Visit https://ollama.ai and click the **Download** button
2. Download the Windows installer
3. Run the downloaded `.exe` file and follow the installation wizard
4. Ollama will be installed and should start automatically

### macOS

1. Visit https://ollama.ai and click the **Download** button
2. Download the macOS installer
3. Open the `.dmg` file and drag Ollama to the Applications folder
4. Launch Ollama from Applications

### Linux

1. Run the installation command:
   ```bash
   curl -fsSL https://ollama.ai/install.sh | sh
   ```
2. Start the Ollama service:
   ```bash
   systemctl --user start ollama
   ```

## Step 2: Verify Ollama Installation

Open your terminal or command prompt and run:

```bash
ollama --version
```

You should see the version number printed (e.g., `ollama version 0.1.0`).

## Step 3: Pull the Llama 3.2 3B Model

This step downloads the model (~2GB). Be patient as this may take 10-30 minutes depending on your internet speed.

```bash
ollama pull llama3.2:3b
```

Once complete, you'll see a confirmation message:

```
pulling manifest
pulling 2c7f3f6a66835e0c...
done: pulling e2688c1a837...
digest: sha256:...
status: success
```

## Step 4: Verify the Model Works (Optional)

Run the model interactively to confirm it's working:

```bash
ollama run llama3.2:3b
```

You should see a prompt. Type a test message and press Enter. The model should respond. Type `/bye` to exit.

```
>>> Hello, how are you?
I'm doing well, thank you for asking. How can I assist you today?

/bye
```

## Step 5: Set Up the Python Environment

Navigate to your project directory and create a virtual environment:

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

Your terminal should now show `(venv)` in the prompt.

## Step 6: Install Python Dependencies

While your virtual environment is activated, install the required packages:

```bash
pip install requests
```

The `requests` library is needed to communicate with the Ollama API. The `datasets` library mentioned in the project is optional (only used if you want to directly load the Ubuntu Dialogue Corpus).

## Step 7: Run the Chatbot

Ensure Ollama is running (it should be running in the background), then execute:

```bash
python chatbot.py
```

The script will:

1. Load the prompt templates from `prompts/` directory
2. Test the connection to the Ollama server
3. Process 20 customer queries using both zero-shot and one-shot prompting
4. Generate responses from the model
5. Save all results to `eval/results.md`

**Expected output:**

```
================================================================================
Chic Boutique Customer Support Chatbot - Evaluation
================================================================================
Starting evaluation at 2024-03-26 14:30:00

Loading prompt templates...
✓ Templates loaded successfully

Checking Ollama connection...
✓ Ollama connection established

Processing query 1/20: How do I track my order after placing it?...
  Generating zero-shot response... ✓
  Generating one-shot response... ✓

[... processing continues for all 20 queries ...]

================================================================================
✓ Evaluation completed at 2024-03-26 15:15:00
✓ Results saved to eval/results.md
================================================================================
```

## Step 8: Review and Score the Results

1. Open `eval/results.md` in a text editor
2. Review each response pair (zero-shot vs. one-shot)
3. Fill in the scoring rubric for each query:
   - **Relevance (1-5):** How well the response addresses the query
   - **Coherence (1-5):** Grammar and clarity
   - **Helpfulness (1-5):** Usefulness and actionability
4. Save your scores

## Step 9: Write Your Analysis Report

Using the scored results, write your analysis in `report.md`:

1. **Introduction:** State the project goals
2. **Methodology:** Describe your approach and scoring rubric
3. **Results & Analysis:** Present data and patterns
4. **Conclusion:** Summarize findings and recommend next steps

## Troubleshooting

### Issue: "Error: Could not connect to Ollama server"

**Solution:** 
- Verify Ollama is running (look for the Ollama icon in your system tray/menu bar)
- On Linux, check: `systemctl --user status ollama`
- Restart Ollama if needed
- Verify the API is accessible: `curl http://localhost:11434/api/tags`

### Issue: Model responses are very slow

**Solution:** This is normal on CPU. The Llama 3.2 3B model requires:
- More time on older machines (30+ seconds per response)
- Less time on newer machines with fast CPUs (5-15 seconds)
- GPU acceleration would significantly improve speed (if your hardware supports it)

### Issue: "Error: Could not parse response from Ollama server"

**Solution:**
- The model might not be loaded. Run: `ollama pull llama3.2:3b`
- Restart Ollama
- Verify the model is available: `ollama list`

### Issue: Python module not found (requests)

**Solution:**
- Make sure your virtual environment is activated (you should see `(venv)` in your terminal)
- Reinstall packages: `pip install requests`

### Issue: Port 11434 is already in use

**Solution:**
- Another instance of Ollama might be running
- Close other Ollama windows
- On Linux, restart the service: `systemctl --user restart ollama`

## Project File Structure

```
project-directory/
├── chatbot.py                      # Main script
├── setup.md                        # This file
├── README.md                       # Project overview
├── report.md                       # Final analysis (created after evaluation)
├── prompts/
│   ├── zero_shot_template.txt     # Zero-shot prompt template
│   └── one_shot_template.txt      # One-shot prompt template
└── eval/
    └── results.md                 # Generated results file (created after running chatbot.py)
```

## Additional Resources

- **Ollama Documentation:** https://ollama.ai
- **Llama 3.2 Model Details:** https://via.hypothes.is/https://github.com/meta-llama
- **Python Requests Library:** https://requests.readthedocs.io/
- **Prompt Engineering Best Practices:** https://platform.openai.com/docs/guides/prompt-engineering

## Next Steps

1. Complete all setup steps above
2. Run `python chatbot.py` to generate evaluation results
3. Score the responses in `eval/results.md`
4. Write your analysis in `report.md`
5. Submit your code and analysis to GitHub

---

**Last Updated:** March 2024  
**Author:** Your Name  
**Project:** Offline Customer Support Chatbot with Ollama and Llama 3.2
