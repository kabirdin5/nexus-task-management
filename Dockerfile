FROM python:3.11-slim
WORKDIR /app
COPY server/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV TEMPLATE_PATH=/app/frontend/templates
EXPOSE 5000
CMD ["python3", "server/app.py"]