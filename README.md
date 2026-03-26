# Offline Customer Support Chatbot with Ollama and Llama 3.2

A practical demonstration of building a privacy-preserving, offline customer support chatbot using local large language models. This project leverages Meta's Llama 3.2 3B model and Ollama to create a functional chatbot that requires no cloud API calls or external services.

## 📋 Project Overview

This project explores the feasibility and performance of using a local, open-source language model for customer support chat. It implements a Chic Boutique e-commerce customer support agent and compares two fundamental prompting techniques: **zero-shot** and **one-shot** prompting.

### Key Features

- ✅ **100% Offline:** No data leaves your machine; all processing happens locally
- ✅ **Privacy-First:** Handles sensitive customer information securely
- ✅ **Cost-Effective:** Eliminates per-request API charges
- ✅ **Prompt Engineering:** Demonstrates zero-shot vs. one-shot techniques
- ✅ **Systematic Evaluation:** Includes manual scoring methodology for LLM performance
- ✅ **Easy to Deploy:** Uses Ollama for seamless model management

## 🎯 Objectives

1. Deploy and interact with an open-source LLM locally
2. Master fundamental prompt engineering techniques
3. Develop a methodology for manually evaluating model performance
4. Assess the suitability of Llama 3.2 3B for customer support tasks
5. Compare zero-shot vs. one-shot prompting effectiveness

## 🏗️ Architecture

```
┌─────────────────────────────────────────┐
│          chatbot.py                     │
│   (Python Script - Main Orchestrator)   │
└────────────────┬────────────────────────┘
                 │
                 ├─ Loads templates from prompts/
                 ├─ Generates 20 queries
                 │
                 v
         ┌───────────────────┐
         │  HTTP POST        │
         │  localhost:11434/ │
         │  api/generate     │
         └────────┬──────────┘
                  │
                  v
         ┌───────────────────┐
         │  Ollama Server    │
         │  (Inference API)  │
         └────────┬──────────┘
                  │
                  v
         ┌───────────────────┐
         │ Llama 3.2 3B      │
         │ (Model Execution) │
         └────────┬──────────┘
                  │
                  v
         ┌───────────────────┐
         │ Generated Response│
         │ (JSON format)     │
         └────────┬──────────┘
                  │
                  v
        ┌──────────────────────┐
        │  eval/results.md     │
        │  (Markdown output)   │
        └──────────────────────┘
```

## 📊 Prompting Techniques Compared

### Zero-Shot Prompting
Instructs the model to perform a task **without prior examples**. Relies entirely on the model's training to understand instructions.

**Template:**
```
You are a helpful, friendly customer support agent for Chic Boutique...

Customer Query: "How do I track my order?"
Agent Response:
```

### One-Shot Prompting
Provides **one complete example** before the actual task, helping the model understand the desired tone, format, and style.

**Template:**
```
You are a helpful, friendly customer support agent for Chic Boutique...

--- EXAMPLE START ---
Customer Query: "What is your return policy?"
Agent Response: "We offer a 30-day return policy for all unworn items..."
--- EXAMPLE END ---

Customer Query: "How do I track my order?"
Agent Response:
```

## 🔄 Workflow

1. **Environment Setup**
   - Install Ollama
   - Download Llama 3.2 3B model

2. **Query Preparation**
   - 20 customer support queries adapted to e-commerce context

3. **Prompt Engineering**
   - Zero-shot template (`prompts/zero_shot_template.txt`)
   - One-shot template (`prompts/one_shot_template.txt`)

4. **Evaluation**
   - Run `chatbot.py` to generate responses
   - Manual scoring using rubric
   - Results saved to `eval/results.md`

5. **Analysis**
   - Compare prompting methods
   - Document findings in `report.md`

## 📁 Project Structure

```
project-directory/
├── README.md                           # This file
├── setup.md                            # Detailed setup instructions
├── report.md                           # Final analysis report
├── chatbot.py                          # Main execution script
├── prompts/
│   ├── zero_shot_template.txt          # Zero-shot prompt template
│   └── one_shot_template.txt           # One-shot prompt template
└── eval/
    └── results.md                      # Evaluation results & scores
```

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- 4GB+ RAM (8GB+ recommended)
- ~3GB disk space
- Internet connection (for setup only)

### Setup and Run

```bash
# 1. Install Ollama from https://ollama.ai

# 2. Pull the model
ollama pull llama3.2:3b

# 3. Create Python virtual environment
python -m venv venv

# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install requests

# 5. Run the chatbot
python chatbot.py

# 6. Review results
# - Open eval/results.md
# - Score each response using the rubric
# - Run analysis and write report.md
```

For detailed setup instructions, see [setup.md](setup.md).

## 📈 Evaluation Rubric

Each response is scored on three dimensions:

| Dimension | Score 1 | Score 3 | Score 5 |
|-----------|---------|---------|---------|
| **Relevance** | Irrelevant | Somewhat relevant | Perfectly relevant |
| **Coherence** | Incoherent | Mostly clear | Flawless grammar & clarity |
| **Helpfulness** | Not helpful | Somewhat helpful | Highly actionable |

## 🔬 Sample Queries Evaluated

The chatbot evaluates 20 customer support queries covering:

- Order tracking
- Return policies
- Payment methods
- Account issues
- Shipping information
- Discount codes
- Product information
- Promotions
- And more...

## 💡 Key Insights

### Why Local LLMs Matter

1. **Privacy:** No customer data transmitted to third-party servers
2. **Compliance:** Easier to meet GDPR, CCPA, and other regulations
3. **Cost:** Eliminates per-request API pricing
4. **Control:** Full customization without vendor constraints
5. **Transparency:** Open-weight models allow inspection and auditing

### Limitations of Local Deployment

1. **Speed:** Slower inference on CPU compared to GPU/cloud services
2. **Knowledge Cutoff:** Training data has a fixed cutoff date
3. **Hallucination:** Model can generate plausible but false information
4. **No Real-Time Data:** Cannot access live order systems without integration
5. **Limited Scalability:** Single-machine deployment may not handle high volume

## 🛠️ Technology Stack

- **Language Model:** Llama 3.2 3B (Meta AI)
- **Model Server:** Ollama (Open-source)
- **Programming Language:** Python 3
- **HTTP Client:** Python requests library
- **Output Format:** Markdown

## 📖 How to Use This Repository

1. **Clone/fork** this repository
2. **Follow** [setup.md](setup.md) for environment configuration
3. **Run** `python chatbot.py` to generate evaluation data
4. **Score** responses in `eval/results.md` using the provided rubric
5. **Analyze** results and write your findings in `report.md`
6. **Submit** pull request or publish as a portfolio project

## 🎓 Learning Outcomes

By completing this project, you will:

- ✅ Understand how LLMs work and their capabilities/limitations
- ✅ Gain hands-on experience with prompt engineering
- ✅ Learn to systematically evaluate LLM performance
- ✅ Implement local model serving and API integration
- ✅ Develop methodology for private, on-premise AI solutions
- ✅ Create documentation for ML projects

## 🐛 Troubleshooting

**Ollama not connecting?**
- Ensure Ollama is running in the background
- Check `http://localhost:11434` is accessible
- Restart Ollama if needed

**Model responses too slow?**
- This is normal on CPU (5-30 seconds expected)
- Consider GPU acceleration for production

**Model not loaded?**
- Run `ollama list` to verify the model
- Run `ollama pull llama3.2:3b` to reload

See [setup.md](setup.md) for more troubleshooting tips.

## 📚 Additional Resources

- [Ollama Official Website](https://ollama.ai)
- [Meta Llama Model Card](https://github.com/meta-llama/llama)
- [Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering)
- [LLM Hallucination Research](https://arxiv.org/abs/2305.13242)
- [Ubuntu Dialogue Corpus](https://huggingface.co/datasets/rguo12/ubuntu_dialogue_corpus)

## 🤝 Contributing

This is an educational project. Feel free to:
- Extend it with different models (Mistral, Phi, etc.)
- Add more sophisticated evaluation metrics
- Implement GUI for easier interaction
- Create API wrapper for production use
- Port to other languages

## 📄 License

This project is provided as educational material. Llama models are subject to their own license terms.

## ✍️ Authors

- **Created:** March 2024
- **Adapted from:** Ubuntu Dialogue Corpus, Meta Llama 3.2 Model
- **For:** Offline LLM Deployment & Prompt Engineering Education

---

**Last Updated:** March 2024

### Quick Links
- 📖 [Setup Guide](setup.md)
- 📊 [Results & Evaluation](eval/results.md)
- 📋 [Final Report](report.md)
- 💻 [Main Script](chatbot.py)

---

**Ready to get started?** Follow the Quick Start guide above or see [setup.md](setup.md) for detailed instructions.
