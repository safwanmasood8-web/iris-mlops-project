resource "kubernetes_namespace" "ml_namespace" {
  metadata {
    name = "mlflow-k8s-cluster"
  }
}