import logging
from groq import Groq

def read_prompt_file(file_path):
    """Reads the prompt from a specified file."""
    try:
        with open(file_path, 'r') as file:
            return file.read()
    except FileNotFoundError:
        logging.error(f"Prompt file not found: {file_path}")
        raise
    except Exception as e:
        logging.error(f"Error reading prompt file: {e}")
        raise

def extract_entities_from_text(input_text, prompt_file_path, api_key):
    """Extracts entities from input text using the Groq model."""
    prompt = read_prompt_file(prompt_file_path)

    final_prompt = f"{prompt}\n\nSentence: {input_text}\nEntities:"
    
    if not api_key:
        logging.error("API key must be provided.")
        raise ValueError("API key is not set.")

    client = Groq(api_key=api_key)

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant that extracts specific entities from supply chain, logistics, and shipment-related information."
                },
                {
                    "role": "user",
                    "content": final_prompt,
                }
            ],
            model="llama3-8b-8192",  # Using the LLaMA 3.1-8B model
        )

        return chat_completion.choices[0].message.content

    except Exception as e:
        logging.error(f"Failed to extract entities: {e}")
        raise