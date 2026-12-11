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
