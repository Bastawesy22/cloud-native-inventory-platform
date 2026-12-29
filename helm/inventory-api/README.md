# inventory-api Helm chart

Deploys the inventory API (3 replicas) and PostgreSQL with a
persistent volume claim.

## Install (local kind)

    kubectl create namespace inventory-helm
    kubectl create secret generic postgres-secret --from-literal=POSTGRES_PASSWORD=inventory-local -n inventory-helm
    helm install inventory helm/inventory-api -n inventory-helm --set replicaCount=1 --wait
    helm upgrade inventory helm/inventory-api -n inventory-helm --reset-values --wait

The first install uses one replica so the database table is created
by a single pod; the upgrade scales to the default replica count.

## Values

Environment-specific settings live in values.yaml: replica count,
image repository/tag/pull policy, service port, resource
requests/limits, and PostgreSQL image, database, user, existing
secret name, and storage size. The database password itself is
never stored in the chart.

## Uninstall

    helm uninstall inventory -n inventory-helm
