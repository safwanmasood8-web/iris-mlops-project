from kfp import dsl
from kfp import compiler

@dsl.component
def preprocess_data():
    print("Component A: Load and preprocess data completed.")

@dsl.component
def train_model():
    print("Component B: Train model completed, model file generated.")

@dsl.component
def evaluate_model():
    print("Component C: Evaluate model completed.")

@dsl.pipeline(
    name='iris-ml-lifecycle-pipeline',
    description='Automated ML workflow for Iris dataset'
)
def iris_pipeline():
    step1 = preprocess_data()
    step2 = train_model().after(step1)
    step3 = evaluate_model().after(step2)

if __name__ == '__main__':
    compiler.Compiler().compile(
        pipeline_func=iris_pipeline,
        package_path='pipeline.yaml'
    )
    print("Success: pipeline.yaml file ban gayi hai!")