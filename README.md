# Chat Interface for Entity Extraction

This project provides a Streamlit application that allows users to interact with a model for extracting entities from sentences related to supply chain, logistics, and shipment information. Users can input sentences, and the application will extract relevant entities and display them in JSON format.

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Data Generation](#data-generation)

## Installation

To set up the project environment, follow these steps:

1. **Create a Conda Environment**:
   ```bash
   conda create -p ./env python==3.11 -y
   ```

2. **Activate the Conda Environment**:
   ```bash
   conda activate ./env
   ```

3. **Install Required Packages**:
   Make sure you have a `requirements.txt` file in your project directory with the necessary dependencies. You can create this file based on your project needs. Here’s an example of what it might contain:

   ```plaintext
   streamlit
   faker
   groq
   ```

   Then install the packages using:
   ```bash
   pip install -r requirements.txt
   ```

4. **Generate Data Samples and Prompt Format**:
   Run the following command to create data samples and set up prompt formats:
   ```bash
   python main.py
   ```

5. **Run the Streamlit Application**:
   Start the Streamlit application using:
   ```bash
   streamlit run app.py
   ```

## Usage

1. **Enter API Key**: When prompted, enter your API key in the designated input box.
2. **Input Sentences**: Type your query or sentence in the second input box.
3. **Extract Entities**: Click on "Predict" to extract entities from your input sentence.
4. **View Results**: The extracted entities will be displayed in JSON format below your input fields.
5. **Quit Application**: Type "quit" to clear the session and end the chat.


## Data Generation

The `main.py` script generates various sentence examples and saves them in JSON format for training or testing purposes. The `DataGenerator` class creates dynamic data using the Faker library and generates sentences based on predefined templates.

### Example Sentence Types

The following sentence types are generated:

- Short
- Intermediate
- Long
- Very Long
- Very Detailed

Each example includes relevant entities such as shipment ID, order ID, carrier, product description, etc.
