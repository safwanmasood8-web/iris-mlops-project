import mlflow
import mlflow.sklearn
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# MLflow local server ka address
mlflow.set_tracking_uri("http://127.0.0.1:5000")
mlflow.set_experiment("Iris_Project_Experiment")

with mlflow.start_run() as run:
    # 1. Load Data (Component A)
    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.2, random_state=42)
    
    # 2. Train Model (Component B)
    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X_train, y_train)
    
    # 3. Evaluate Model (Component C)
    accuracy = model.score(X_test, y_test)
    mlflow.log_metric("accuracy", accuracy)
    print(f"Model Accuracy: {accuracy}")
    
    # 4. Register Model in MLflow Model Registry
    mlflow.sklearn.log_model(
        sk_model=model,
        artifact_path="iris-model",
        registered_model_name="IrisModel"
    )
    print("Success: Model MLflow Registry mein register ho gaya hai!")