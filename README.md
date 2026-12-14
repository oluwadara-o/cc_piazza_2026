This is the backend for Piazza a social media application to 
allow user to make and read posts via the API

Set Up Instructions
```shell
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Running the Server
```shell
uvicorn main:app --reload
```

Testing:
```shell
python -m pytest
```

(from homework 4)
Generate and set a (32 character) JWT_SECRET to hash your password. Keep this token secret and do not share it If you lose it, users will not be able to log in.

python -c "import secrets; print(secrets.token_hex(32))"
$env:JWT_SECRET = "paste-your-generated-value-here"

# Docker Deployment
Update the JWT_SECRET and DATABASE_URL in the .env file. 
You may use the .env.example file as a template and then run
```commandline
mv deployment/.env.example deployment/.env
```
### Pull the docker image from docker hub
```commandline
docker pull daraodmg/piazza-api@sha256:dbf44a2234ddb9482cdd172c4b9419aac927511c91fd4a613b4ceaec91f294b3
```
# To run:
```commandline
docker run -d --name piazza-container -p 80:8000 --env-file deployment/.env \
   --mount type=volume,source=piazza-data,target=/data \
   piazza-api:9
```

# GKE
### How to run artifacts
Copy the deployment files from the GKE folder

Update the deployment.yaml file to add the JWT_SECRET
You can also update this file Images

The images used for evidence gathering are:
```commandline
docker pull \
    europe-west1-docker.pkg.dev/bbk-advanced-cc-dara-2026/piazza-app-repo/piazza-coursework@sha256:a890ecb37bf032c08e287905927ffa94a0c4cb21401b108e630a6b20c17441ba
docker pull \
    europe-west1-docker.pkg.dev/bbk-advanced-cc-dara-2026/piazza-app-repo/piazza-coursework@sha256:348d50375eecb2968ef508092b92705926eac234ff2cc7183909534b84c46566
```

When the YAML file is ready we need to create a kuberneted cluster
and connect to it
```commandline
gcloud container clusters get-credentials <cluster_name> --zone <zone> --project <project_name>
kubectl config set-context --current --namespace=default
kubectl config current-context
kubectl get nodes
```

Next, create the pods and services:
```commandline
kubectl apply -f GKE/
```

Confirm things are running correctly on the console and using
```commandline
kubectl rollout status deployment/piazza-app --timeout=10m
kubectl logs -l app=piazza-app
kubectl get pod
kubectl get service
kubectl get pv 
kubectl get pvc
```