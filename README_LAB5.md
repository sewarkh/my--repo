# AI381 Lab 5 — Kubernetes, GitOps and Observability

This repository extends the supplied AI381 starter. The Kubernetes resources are in `deploy/`,
Argo CD configuration is in `argocd/`, and Prometheus/Grafana configuration is in `monitoring/`.

## Important repository-specific settings

The Argo CD application and default image reference are configured for:

- Git repository: `https://github.com/sewarkh/my--repo.git`
- Container image: `ghcr.io/sewarkh/my--repo:latest`

The CI workflows can build and publish an image to GHCR only when the repository's Actions
workflow permissions allow write access to packages and the package is accessible to the repo.
A successful build job does not prove that the image can run on Minikube; deploy and runtime
checks must still be performed on the student's machine.

## Local checks (Windows with WSL2 Ubuntu)

From the repository root in WSL2:

```bash
python -m pip install -r requirements-dev.txt
python -m src.train.train
pytest -q
```

Build and run the API locally:

```bash
docker build -t churn-api:lab5 .
docker run --rm -p 8000:8000 churn-api:lab5
```

In another terminal, check `/health`, `/predict`, and `/metrics` at `http://localhost:8000`.

## Kubernetes notes

The `deploy/` manifests include a namespace, Deployment with resource requests/limits and health
probes, a ClusterIP Service, an HPA and a Gateway API Gateway/HTTPRoute. The Gateway resource
requires a Gateway API CRD and a compatible controller; it will not become routable merely by
applying the YAML. For a local Minikube demonstration, use the Service with port-forwarding if
no Gateway controller has been installed.

Apply the core resources only after the image exists and is pullable:

```bash
kubectl apply -f deploy/namespace.yaml
kubectl apply -f deploy/deployment.yaml -f deploy/service.yaml -f deploy/hpa.yaml
kubectl -n churn get pods,svc,hpa
```

Install a Gateway API controller before applying `deploy/gateway.yaml`. Install the
kube-prometheus-stack using `monitoring/values.yaml`, then apply the ServiceMonitor and
PrometheusRule resources. The dashboard JSON is in
`monitoring/grafana/dashboards/churn-api.json`.

## Drift report and cost estimate

Install `requirements-mlops.txt`, then run `python scripts/drift_report.py`. The report compares
the supplied datasets after a deliberate 35% shift to the current monthly charge feature; this
is a controlled demonstration, not evidence of live production drift. `COST.md` documents the
AKS estimate assumptions and must be completed with a region and SKUs from the Azure Pricing
Calculator before quoting a numeric monthly total.

## Evidence still to capture on the student's machine

Minikube pod readiness, HPA behavior under load, Argo CD sync/rollback, Prometheus/Grafana
screens, an actual Evidently HTML report, and the final video all require running the stack and
capturing real output. They are not claimed as completed by this repository scaffold.
