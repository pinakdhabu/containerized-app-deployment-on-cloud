FROM python:3.9-slim

WORKDIR /app

# Install dependencies
COPY health_monitor/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the app code
COPY . .

# Create the logs directory inside the container
RUN mkdir -p logs

EXPOSE 8888

# Run the app (using the module flag since you have __main__.py)
CMD ["python", "-m", "health_monitor"]
