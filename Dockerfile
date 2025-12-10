# Use Python 3.11 slim image as base
FROM python:3.11-slim
# Set working directory to /app
WORKDIR /app
# Copy requirements file 
COPY server/requirements.txt ./requirements.txt
# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt
# Copy all project files to container
COPY . .
# Set environment variable for template path
ENV TEMPLATE_PATH=/app/frontend/templates
# Expose port 5000 for Flask app
EXPOSE 5000
# Run Flask application
CMD ["python3", "server/app.py"]