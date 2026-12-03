# ML Zoomcamp 2026 - Homework 10: Kubernetes

Deployment of the lead-scoring API (from Homework 5) to a local Kubernetes
cluster created with `kind`.

## Answers

| Question | Answer |
|---|---|
| Q1. Prediction from the local Docker container | 0.770 (`0.769799`) |
| Q2. Kind and kubectl versions | 0.33.0 and v5.7.1 |
| Q3. Smallest deployable compute unit | Pod |
| Q4. Service type | ClusterIP |
| Q5. Command to load a local image into kind | `kind load docker-image` |
| Q6. Container port | 9696 |
| Q7. Service selector label | `app: subscription` |
| Q8. `maxReplicas` in the HPA | 3 |

## Repository layout

```
10-kubernetes/
  README.md
  app/                  # FastAPI app from Homework 5, used to build the image
    Dockerfile
    predict.py
    model.py
    q6_test.py          # sends a test request and prints the prediction
    pipeline.bin
    feature_defaults.json
    model_metadata.json
    pyproject.toml
    uv.lock
    .python-version
  k8s/                  # Kubernetes manifests
    deployment.yaml
    service.yaml
    hpa.yaml
```

The manifests were provided as starting-point templates. I filled in and
verified the required values (service type, container port, selector label,
HPA bounds) and applied them to the cluster.

## Steps

1. Build the image and test it locally (Q1):

   ```
   cd app
   docker build -t zoomcamp-model:2026-hw10 .
   docker run --rm -p 9696:9696 zoomcamp-model:2026-hw10
   python q6_test.py
   ```

2. Create the cluster and load the image into it (Q5):

   ```
   kind create cluster --name mlzoomcamp-2026
   kind load docker-image zoomcamp-model:2026-hw10 --name mlzoomcamp-2026
   ```

3. Apply the manifests:

   ```
   kubectl apply -f k8s/deployment.yaml
   kubectl apply -f k8s/service.yaml
   kubectl apply -f k8s/hpa.yaml
   ```

4. Forward the service port and test the API running inside the cluster:

   ```
   kubectl port-forward service/subscription 9696:80
   python app/q6_test.py
   ```

   Result: `{'conversion_probability': 0.769799, 'conversion': True}`.
   It matches the local Docker result from Q1.

## Cleanup

```
kind delete cluster --name mlzoomcamp-2026
```
