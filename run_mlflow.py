import os
import subprocess

# MLflow ki security settings ko script ke andar hi force kar rahe hain
os.environ["MLFLOW_SERVER_ALLOWED_HOSTS"] = "*"

print("Starting MLflow Server with bypassed host security...")
subprocess.run([
    "python", "-m", "mlflow", "server",
    "--host", "0.0.0.0",
    "--port", "5000"
])