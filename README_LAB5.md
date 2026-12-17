# AI381 Lab 5 additions — Kubernetes and observability

This folder is a student working scaffold built on the supplied Lab 5 starter. It is not a
claim that a cluster, GitHub Actions run, Argo CD sync, alert, load test, or drift analysis has
already succeeded. Run each check and keep your own screenshots/video evidence.

## Before deploying

1. Run the starter locally and its tests (commands in the original README).
2. Build and publish the image with the existing GitHub Actions workflow. Make the GHCR package
   readable by your cluster.
3. Replace `OWNER/REPO` in `deploy/deployment.yaml` and `argocd/application.yaml`.
4. Install Minikube, kubectl, Helm, and the Gateway API controller/CRDs. The Gateway resource
   uses `gatewayClassName: eg`; install Envoy Gateway and confirm that class exists first.
5. Enable `metrics-server` and confirm `kubectl top nodes` works.

## Local cluster

```bash
minikube start --driver=docker --cpus=4 --memory=6144
minikube addons enable metrics-server
kubectl top nodes
```

Install Gateway API CRDs and Envoy Gateway using the current official installation instructions
for the version you choose. Verify `kubectl get gatewayclass` shows `eg` before applying
`deploy/gateway.yaml`.

## Deploy and inspect

```bash
kubectl apply -f deploy/namespace.yaml
kubectl apply -f deploy/deployment.yaml
kubectl apply -f deploy/service.yaml
kubectl apply -f deploy/hpa.yaml
kubectl apply -f deploy/gateway.yaml
kubectl get pods -n churn -w
kubectl get svc,hpa,gateway,httproute -n churn
```

The Argo CD `Application` is a GitOps resource. Install Argo CD, replace the repository URL,
then apply `argocd/application.yaml`. Do not apply the Application before replacing OWNER/REPO.

## Monitoring

```bash
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update
helm install monitoring prometheus-community/kube-prometheus-stack \
  -n monitoring --create-namespace -f monitoring/values.yaml
kubectl apply -f monitoring/servicemonitor.yaml
kubectl apply -f monitoring/prometheusrule.yaml
```

Import `monitoring/grafana/dashboards/churn-api.json` into Grafana if the dashboard sidecar
is not configured to load it automatically. The dashboard has the four required panels.

## Load test and drift

Run the service locally or expose the Gateway, then set `BASE_URL` to its reachable URL:

```bash
BASE_URL=http://127.0.0.1:8000 k6 run loadtest/k6.js
python -m pip install -r requirements-mlops.txt
python scripts/drift_report.py
```

On Windows PowerShell, set the variable with `$env:BASE_URL='http://127.0.0.1:8000'` before
running k6. Save the generated `reports/drift-report.html` as evidence after you inspect it.

## Important validation notes

- The API image needs the model artifacts created by the training workflow/build.
- HPA needs metrics-server and working CPU requests.
- Gateway API needs both its CRDs and a controller; the HTTPRoute alone is not enough.
- Argo CD needs access to the repository and an image that the cluster can pull.
- The AKS cost file is an estimate template; fill it with a dated Azure Pricing Calculator quote.
- Test the bad rollout and rollback in a disposable environment; do not leave the bad image deployed.
- This scaffold must be validated on your own Windows/WSL2 setup before submission.
