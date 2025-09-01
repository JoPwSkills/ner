from src.data_generation import DataGenerator  # Importing DataGenerator from data_generation.py
from src.prompt_formatter import PromptFormatter  # Importing PromptFormatter from prompt_formatter.py
from src.config.file_paths import FEW_SHOT_EXAMPLES_PATH  # Path where NER data is stored

def main():
    # Step 1: Generate NER examples
    print("Generating NER examples...")
    generator = DataGenerator()
    generator.generate_examples()  # Generates examples and saves them to NER_DATA_FILE

    # Step 2: Format prompt with few-shot examples
    print("Formatting prompt with few-shot examples...")
    formatter = PromptFormatter(FEW_SHOT_EXAMPLES_PATH)
    
    # Generate and save the formatted prompt
    formatter.generate_and_save_prompt()

    print("Process completed successfully.")

if __name__ == "__main__":
    main()