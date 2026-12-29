# Kubernetes (local, kind)

Run the full stack on a local kind cluster.

## Prerequisites

- Docker, kubectl, kind

## Steps

```bash
kind create cluster --name inventory

docker build -t inventory-api:local .
kind load docker-image inventory-api:local --name inventory

kubectl create secret generic postgres-secret \
  --from-literal=POSTGRES_PASSWORD=inventory-local

kubectl apply -f k8s/postgres.yaml
kubectl rollout status deployment/db

kubectl apply -f k8s/api.yaml
kubectl rollout status deployment/api
```

## Try it

```bash
kubectl port-forward svc/api 5000:80
curl http://localhost:5000/ready
curl http://localhost:5000/api/items
```

## Clean up

```bash
kind delete cluster --name inventory
```

Notes:

- The database password is created as a Kubernetes Secret and is never
  committed to git. The value above is for local development only.
- The API runs 3 replicas with liveness (`/health`) and readiness
  (`/ready`) probes. PostgreSQL data persists on a 1Gi volume claim.