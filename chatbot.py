import requests
import json
import time
from datetime import datetime

# Configuration
OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

# 20 Adapted E-commerce queries (from Ubuntu Dialogue Corpus context)
CUSTOMER_QUERIES = [
    "How do I track my order after placing it?",
    "My discount code isn't working at checkout.",
    "What is your return policy for clothing items?",
    "I received a damaged product. What should I do?",
    "How long does shipping usually take?",
    "Can I change my order after placing it?",
    "What payment methods do you accept?",
    "How do I create an account on your website?",
    "My account password isn't working. How can I reset it?",
    "Do you have a size guide for shoes?",
    "Is there a way to get free shipping?",
    "Can I cancel my order before it ships?",
    "How do I apply a gift card to my purchase?",
    "What is your policy on international shipping?",
    "I haven't received my order yet. Can you help?",
    "Do you offer student discounts?",
    "How can I contact customer support?",
    "What's your refund process if an item doesn't fit?",
    "Are there any current sales or promotions?",
    "Can I update my shipping address after ordering?"
]

def load_template(template_path):
    """Load a prompt template from file."""
    try:
        with open(template_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: Template file not found: {template_path}")
        return None

def query_ollama(prompt):
    """
    Send a prompt to the Ollama API and retrieve the model's response.
    
    Args:
        prompt (str): The formatted prompt to send to the model
        
    Returns:
        str: The model's response text, or an error message
    """
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False  # We want the full response at once
    }
    
    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload, timeout=300)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        # The actual response text is in the 'response' key of the JSON
        result = json.loads(response.text).get("response", "").strip()
        return result
    except requests.exceptions.ConnectionError:
        return "Error: Could not connect to Ollama server. Please ensure Ollama is running on http://localhost:11434"
    except requests.exceptions.Timeout:
        return "Error: Request to Ollama server timed out. The model may be taking too long to generate a response."
    except requests.exceptions.RequestException as e:
        return f"Error: Could not get a response from the model: {str(e)}"
    except json.JSONDecodeError:
        return "Error: Could not parse response from Ollama server."

def format_markdown_table_row(query_num, query, method, response):
    """Format a row for the markdown table."""
    # Escape pipes and newlines in response for markdown table
    response_clean = response.replace('\n', ' ').replace('|', '\\|')[:100] + "..."
    return f"| {query_num} | {query} | {method} | {response_clean} | | | |"

def main():
    """Main execution function."""
    print("=" * 80)
    print("Chic Boutique Customer Support Chatbot - Evaluation")
    print("=" * 80)
    print(f"Starting evaluation at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Load templates
    print("Loading prompt templates...")
    zero_shot_template = load_template("prompts/zero_shot_template.txt")
    one_shot_template = load_template("prompts/one_shot_template.txt")
    
    if not zero_shot_template or not one_shot_template:
        print("Error: Could not load prompt templates. Exiting.")
        return
    
    print("✓ Templates loaded successfully")
    print()
    
    # Check Ollama connection
    print("Checking Ollama connection...")
    test_prompt = "Hello"
    test_response = query_ollama(test_prompt)
    
    if "Error:" in test_response:
        print(f"✗ Connection failed: {test_response}")
        print("Please ensure Ollama is running and the model 'llama3.2:3b' is loaded.")
        return
    
    print("✓ Ollama connection established")
    print()
    
    # Open results file for writing
    try:
        results_file = open("eval/results.md", "w", encoding='utf-8')
    except IOError as e:
        print(f"Error: Could not open eval/results.md for writing: {e}")
        return
    
    # Write markdown header and scoring rubric
    results_file.write("# Customer Support Chatbot Evaluation Results\n\n")
    results_file.write(f"**Evaluation Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
    results_file.write("## Scoring Rubric\n\n")
    results_file.write("- **Relevance (1-5):** How well does the response address the customer's query? (1 = Irrelevant, 5 = Perfectly relevant)\n")
    results_file.write("- **Coherence (1-5):** Is the response grammatically correct and easy to understand? (1 = Incoherent, 5 = Flawless)\n")
    results_file.write("- **Helpfulness (1-5):** Does the response provide a useful, actionable answer? (1 = Not helpful, 5 = Very helpful)\n\n")
    
    results_file.write("## Results Table\n\n")
    results_file.write("| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n")
    results_file.write("|---------|----------------|------------------|----------|-----------------|-----------------|-------------------|\n")
    
    # Process each query
    total_queries = len(CUSTOMER_QUERIES)
    
    for query_num, query in enumerate(CUSTOMER_QUERIES, 1):
        print(f"Processing query {query_num}/{total_queries}: {query[:50]}...")
        
        # Generate zero-shot response
        zero_shot_prompt = zero_shot_template.format(query=query)
        print(f"  Generating zero-shot response...", end="", flush=True)
        zero_shot_response = query_ollama(zero_shot_prompt)
        print(" ✓")
        
        # Log zero-shot result
        response_preview = zero_shot_response[:80].replace('\n', ' ')
        results_file.write(f"| {query_num} | {query} | Zero-Shot | {response_preview}... | | | |\n")
        
        # Small delay between requests
        time.sleep(1)
        
        # Generate one-shot response
        one_shot_prompt = one_shot_template.format(query=query)
        print(f"  Generating one-shot response...", end="", flush=True)
        one_shot_response = query_ollama(one_shot_prompt)
        print(" ✓")
        
        # Log one-shot result
        response_preview = one_shot_response[:80].replace('\n', ' ')
        results_file.write(f"| {query_num} | {query} | One-Shot | {response_preview}... | | | |\n")
        
        # Small delay between queries
        time.sleep(1)
        
        print()
    
    # Write detailed results section
    results_file.write("\n## Detailed Results\n\n")
    
    for query_num, query in enumerate(CUSTOMER_QUERIES, 1):
        results_file.write(f"### Query {query_num}: {query}\n\n")
        
        # Generate responses again for detailed logging
        zero_shot_prompt = zero_shot_template.format(query=query)
        zero_shot_response = query_ollama(zero_shot_prompt)
        time.sleep(0.5)
        
        one_shot_prompt = one_shot_template.format(query=query)
        one_shot_response = query_ollama(one_shot_prompt)
        time.sleep(0.5)
        
        results_file.write(f"**Zero-Shot Response:**\n{zero_shot_response}\n\n")
        results_file.write(f"**One-Shot Response:**\n{one_shot_response}\n\n")
        results_file.write("**Scores:**\n")
        results_file.write("- Relevance (1-5): [ ] (Zero-Shot) [ ] (One-Shot)\n")
        results_file.write("- Coherence (1-5): [ ] (Zero-Shot) [ ] (One-Shot)\n")
        results_file.write("- Helpfulness (1-5): [ ] (Zero-Shot) [ ] (One-Shot)\n\n")
        results_file.write("---\n\n")
    
    results_file.close()
    
    print("=" * 80)
    print(f"✓ Evaluation completed at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"✓ Results saved to eval/results.md")
    print("=" * 80)
    print("\nNext steps:")
    print("1. Open eval/results.md and review the responses")
    print("2. Fill in the scoring rubric for each response (1-5 for each criterion)")
    print("3. Analyze the results in your report.md")

if __name__ == "__main__":
    main()
