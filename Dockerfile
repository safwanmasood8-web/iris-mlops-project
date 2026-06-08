FROM python:3.9-slim

WORKDIR /app

# Sabhi zaruri files copy karo
COPY . .

# Dependencies install karo
RUN pip install mlflow scikit-learn pandas

# Container start hote hi model serve kare
CMD ["mlflow", "models", "serve", "-m", "models:/IrisModel/1", "--host", "0.0.0.0", "--port", "5000"]