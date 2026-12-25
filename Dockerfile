# Use official lightweight Python 3.11 runtime image
FROM python:3.11-slim

# Configure Python environment variables for clean container execution
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app

# Set application root directory inside container
WORKDIR /app

# Copy requirements first to leverage Docker layer caching
COPY requirements.txt .

# Install Python dependencies without leaving pip cache files
RUN pip install --no-cache-dir -r requirements.txt

# Copy OOP application code and Pytest suite into container
COPY src/ ./src/
COPY tests/ ./tests/

# Create a non-root user for container security hardening
RUN useradd --create-home atmoperator
USER atmoperator

# Default command executed when container starts
CMD ["python", "src/main.py"]
