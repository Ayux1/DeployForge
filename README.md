# DeployForge

Local DevSecOps delivery lab using Python, Docker, Kubernetes, Terraform and Trivy.

## Architecture
Source → unit tests → Docker build → vulnerability scan → local Kubernetes rollout. Terraform demonstrates a local deployment configuration model; it does not provision a cluster.

## Setup and build
Install Python 3.11+, Docker, kind, kubectl, Terraform 1.4+ and Trivy. Clone this repository and enter its directory.

```sh
python -m unittest discover -v
docker build -t deployforge:local .
trivy image --severity HIGH,CRITICAL --exit-code 1 deployforge:local
terraform -chdir=terraform init
terraform -chdir=terraform validate
terraform -chdir=terraform apply
kind create cluster --name deployforge
kind load docker-image deployforge:local --name deployforge
kubectl apply -f k8s/app.yaml
kubectl rollout status deployment/deployforge
kubectl port-forward svc/deployforge 8080:8080
```

## Working
In a second terminal run `curl http://localhost:8080/health` (expected OK). The deployment uses two replicas, resource limits, non-root execution and health probes. CI is configured to test, build, scan and roll out to an ephemeral cluster. A vulnerability finding blocks the pipeline; review and remediate rather than bypassing it.

## Cleanup
Stop port forwarding, run `kind delete cluster --name deployforge` and `terraform -chdir=terraform destroy`.

## Scope
Local learning lab; no paid cloud infrastructure or production CD credentials required. Full pipeline execution must be verified in GitHub Actions.

<!-- Original initialization README -->
# DeployForge

A local release-planning CLI for services with dependencies. Give it a JSON object mapping each service to the services it requires. It groups independent services into parallel stages and places each dependency in an earlier stage.

## Run the example

With Python 3.8+ installed, run:

```sh
python3 deployforge.py example.json
```

The example produces three stages: cache and database together, then api, then frontend. Output is JSON with a single `stages` array. Services within each stage are sorted for repeatable reviews.

A cycle, unknown service, malformed manifest or unreadable file produces a diagnostic and a nonzero exit status. DeployForge computes the order locally. Executing deployment commands and checking service readiness are responsibilities of the calling pipeline.

## Tests

Run `python3 -m unittest -v` from the repository root. The suite covers parallel stages, missing dependencies, cycles and invalid inputs.
