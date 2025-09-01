import json
import logging
import streamlit as st
from src.config.file_paths import PROMPT_TEMPLATE_PATH  # Path for prompt template
from src.logging_function.logger import setup_logging  # Ensure this points to your logger setup
from src.model_inference import extract_entities_from_text  # Importing entity extraction function

# Set up logging
setup_logging()

# Set up Streamlit app
st.title("Chat Interface for Entity Extraction")
st.write("You can chat with the model by entering sentences related to supply chain, logistics, or shipment.")
st.write("Type 'quit' to end the chat.")

# Initialize session state for chat history and API key if not already done
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'api_key' not in st.session_state:
    st.session_state.api_key = None

# Input box for API key
api_key_input = st.text_input("Enter your API Key:", type="password")  # Use password type for security

# Input box for user messages (chat interface)
input_text = st.text_input("Type your message here:")

# Button to handle setting the API key and predicting response
if st.button("Predict"):
    if api_key_input:
        # Store API key in session state
        st.session_state.api_key = api_key_input  
        st.success("API Key set successfully!")

    if input_text.lower() == "quit":
        # Clear the API key from session state
        st.session_state.api_key = None  # Reset session state API key
        st.write("Ending chat. Thank you!")
        st.stop()  # Stop further interactions
        
    if input_text:
        try:
            logging.info(f"Extracting entities from input text: {input_text}")
            # Call the function to extract entities using the prompt template path, passing the API key stored in session state
            entities_response = extract_entities_from_text(input_text, PROMPT_TEMPLATE_PATH, st.session_state.api_key)  
            
            # Log raw response for debugging purposes
            logging.info(f"Raw response from model: {entities_response}")

            # Attempt to parse and validate JSON response
            try:
                entities = json.loads(entities_response)  # Assuming the response is in JSON format
                
                # Store user message and bot response in chat history
                st.session_state.chat_history.append((input_text, entities))
                
                # Display success message and extracted entities in JSON format
                st.success("Entities extracted successfully!")
                st.json(entities)  # Displaying extracted entities
                
                # Display chat history after each interaction
                for user_message, bot_response in st.session_state.chat_history:
                    st.write(f"**User:** {user_message}")
                    st.write(f"**Bot:** {bot_response}")
                    
            except json.JSONDecodeError as e:
                logging.error(f"JSON decoding error: {e} - Response content: {entities_response}")
                st.error("Failed to decode JSON response from the model.")
                
        except Exception as e:
            logging.error(f"Failed to extract entities: {e}")
            st.error(f"Error: {str(e)}")