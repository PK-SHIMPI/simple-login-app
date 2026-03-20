# Base image
FROM python:3.9

# Working directory
WORKDIR /app

# Copy project files
COPY . .

# Install dependencies
RUN pip install flask

# Expose port
EXPOSE 5000

# Run app
CMD ["python", "app.py"]