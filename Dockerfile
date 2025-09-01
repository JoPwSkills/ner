FROM python:3.11-slim-buster

# Set the working directory
WORKDIR /app

# Copy the application code into the container
COPY . /app

# Install Python dependencies
RUN pip install -r requirements.txt

# Expose the port for Streamlit
EXPOSE 8501

# Command to first run main.py and then launch Streamlit
CMD python3 main.py && streamlit run app.py