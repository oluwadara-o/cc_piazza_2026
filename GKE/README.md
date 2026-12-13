### How to run artifacts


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

### Additional References

#### References
https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#updating-a-deployment
https://kubernetes.io/docs/tutorials/configuration/configure-persistent-volume-storage/



#### Debugging
```commandline
kubectl exec -it --root piazza-app-55b75bcb5f-kgjnc -- /bin/bash
kubectl get pods -l app=piazza-app
kubectl logs -l app=piazza-app
kubectl get events
kubectl delete pod piazza-app-55b75bcb5f-kgjnc
```

#### Pre set up- create the resources needed

```commandline
gcloud artifacts repositories create piazza-app-repo --repository-format=docker\
    --location=europe-west1 --description="Docker repository" --mode=standard-repository
```

Create Cluster
```commandline
gcloud beta container \
    --project "bbk-advanced-cc-dara-2026" clusters create "piazza-gke" \
    --zone "europe-west1-b" \
    --no-enable-basic-auth \
    --cluster-version "1.37.1-gke.1552001" \
    --release-channel "regular" \
    --machine-type "e2-standard-2" \
    --image-type "COS_CONTAINERD" \
    --disk-type "pd-balanced" \
    --disk-size "30" \
    --metadata disable-legacy-endpoints=true \
    --num-nodes "1" \
    --logging=SYSTEM,WORKLOAD \
    --monitoring=SYSTEM,STORAGE,POD,DEPLOYMENT,STATEFULSET,DAEMONSET,HPA,JOBSET,CADVISOR,KUBELET,DCGM \
    --enable-ip-alias \
    --network "projects/bbk-advanced-cc-dara-2026/global/networks/default" \
    --subnetwork "projects/bbk-advanced-cc-dara-2026/regions/europe-west1/subnetworks/default" \
    --cluster-ipv4-cidr "/17" \
    --no-enable-intra-node-visibility \
    --default-max-pods-per-node "110" \
    --enable-ip-access \
    --security-posture=standard \
    --workload-vulnerability-scanning=disabled \
    --no-enable-google-cloud-access \
    --addons HorizontalPodAutoscaling,HttpLoadBalancing,NodeLocalDNS,GcePersistentDiskCsiDriver,GcpFilestoreCsiDriver \
    --enable-autoupgrade \
    --enable-autorepair \
    --max-surge-upgrade 1 \
    --max-unavailable-upgrade 0 \
    --binauthz-evaluation-mode=DISABLED \
    --enable-managed-prometheus \
    --enable-shielded-nodes \
    --shielded-integrity-monitoring \
    --no-shielded-secure-boot \
    --node-locations "europe-west1-b"
```

#### Set up for using GC Artifacts

```commandline
PROJECT_ID=bbk-advanced-cc-dara-2026
REPOSITORY=piazza-app-repo
REGION=europe-west1
IMAGE_BASE="${REGION}-docker.pkg.dev/${PROJECT_ID}/${REPOSITORY}/piazza-coursework"
printf '%s\n' "${IMAGE_BASE}:v2"
gcloud container clusters get-credentials piazza-gke --zone europe-west1-b --project bbk-advanced-cc-dara-2026
```


Deploy the image
```commandline
cp GKE/Dockerfile Dockerfile
gcloud builds submit . --tag="${IMAGE_BASE}:v2" \
  --project="$PROJECT_ID" --region="$REGION"
```