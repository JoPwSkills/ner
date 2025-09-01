import json
import logging
from src.config.file_paths import PROMPT_TEMPLATE_PATH  
from src.logging_function.logger import setup_logging 
from src.prompt_sample import format_few_shot_prompt 

# Set up logging
setup_logging()

class PromptFormatter:
    def __init__(self, examples_file_path):
        self.examples_file_path = examples_file_path
        logging.info(f"PromptFormatter initialized with examples file path: {self.examples_file_path}")

    def load_examples(self):
        """Loads examples from a JSON file."""
        try:
            with open(self.examples_file_path, 'r') as file:
                examples = json.load(file)
                logging.info(f"Loaded {len(examples)} examples from {self.examples_file_path}.")
                return examples
        except FileNotFoundError:
            logging.error(f"File not found: {self.examples_file_path}")
            return []
        except json.JSONDecodeError:
            logging.error(f"Error decoding JSON from the file: {self.examples_file_path}")
            return []

    def save_prompt(self, prompt):
        """Saves the formatted prompt to a specified file."""
        try:
            with open(PROMPT_TEMPLATE_PATH, 'w') as file:
                file.write(prompt)
            logging.info(f"Prompt template saved to '{PROMPT_TEMPLATE_PATH}'.")
        except Exception as e:
            logging.error(f"Failed to save prompt template: {e}")

    def generate_and_save_prompt(self):
        """Loads examples, formats the prompt, and saves it."""
        examples = self.load_examples()
        
        if examples:
            prompt = format_few_shot_prompt(examples)  # Call function from prompt_sample.py
            logging.info("Prompt formatted successfully.")
            self.save_prompt(prompt)  # Save the formatted prompt
        else:
            logging.warning("No examples loaded; prompt generation skipped.")
