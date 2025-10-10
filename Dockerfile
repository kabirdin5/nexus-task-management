FROM python:3.11-slim
WORKDIR /usr/src/app
COPY app.py ./
RUN pip install --no-cache-dir -r requirements.txt
EXPOSE 5000
CMD ["python3", "app.py"]