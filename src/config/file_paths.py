import os

# Define paths for data and prompt templates
DATA_PROMPT_DIR = 'data&prompt'
FEW_SHOT_EXAMPLES_PATH = os.path.join(DATA_PROMPT_DIR, 'few_shot_examples.json')
PROMPT_TEMPLATE_PATH = os.path.join(DATA_PROMPT_DIR, 'prompt_template.txt')

# Create the directory if it doesn't exist
os.makedirs(DATA_PROMPT_DIR, exist_ok=True)