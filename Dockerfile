



# Use Python as the base image
FROM python:3.11-slim

# Set the working directory
WORKDIR /app

# Copy the dependency file and install packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all project files into the container
COPY . .

# Expose Streamlit's default port
EXPOSE 8501

# Run the Streamlit app
CMD ["streamlit", "run", "language_picker.py", "--server.address=0.0.0.0", "--server.port=8501"]























# Use Python as the base image
FROM python:3.11-slim

# Set the working directory
WORKDIR /app

# Copy the dependency file and install packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all project files into the container
COPY . .

# Expose Streamlit's default port
EXPOSE 8501

# Run the Streamlit app
CMD ["streamlit", "run", "language_picker.py", "--server.address=0.0.0.0", "--server.port=8501"]









