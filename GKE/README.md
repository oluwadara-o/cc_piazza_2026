Deploy Piazza on Google Kubernetes Engine using:

One API replica.
A Kubernetes Deployment using the Recreate strategy.
A LoadBalancer Service.
A PersistentVolumeClaim mounted at the SQLite database location.
Configuration and a Kubernetes Secret for the required settings.
Keep the JWT signing secret consistent across Pod replacement and application updates. Do not commit real secret values or secret manifests containing credentials.

Demonstrate:

The deployed API works through the Service address.
A post created through the deployed API is stored successfully.
Deleting the application Pod causes Kubernetes to create a replacement.
The replacement Pod can retrieve the previously stored post.
Updating to a second versioned image succeeds and preserves the data.
The cloud resources are cleaned up after evidence collection.

https://docs.cloud.google.com/build/docs/build-push-docker-image
cp CKE/Dockerfile Dockerfile

gcloud artifacts repositories create piazz-app-repo --repository-format=docker \
    --location=europe-west1 --description="Docker repository" --mode=standard-repository

gcloud artifacts repositories create piazza-app-repo --repository-format=docker\
    --location=europe-west1 --description="Docker repository" --mode=standard-repository

#https://stackoverflow.com/questions/58327157/specify-dockerfile-for-gcloud-build-submit

PROJECT_ID=bbk-advanced-cc-dara-2026
REPOSITORY=piazza-app-repo
REGION=europe-west1
IMAGE_BASE="${REGION}-docker.pkg.dev/${PROJECT_ID}/${REPOSITORY}/piazza-coursework"
printf '%s\n' "${IMAGE_BASE}:v2"

gcloud builds submit . --tag="${IMAGE_BASE}:v2" \
  --project="$PROJECT_ID" --region="$REGION"


To create the nodes:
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

gcloud container clusters get-credentials piazza-gke --zone europe-west1-b --project bbk-advanced-cc-dara-2026

kubectl config current-context
kubectl get nodes
kubectl config set-context --current --namespace=default

kubectl config current-context
grep 'image:' GKE/deployment.yaml

kubectl apply -f GKE/
kubectl rollout status deployment/piazza-app --timeout=10m
kubectl get pods -l app=piazza-app
kubectl get service piazza-app

Replace Strategy
https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#updating-a-deployment
.spec.strategy.type==Recreate.

LoadBalancer
kubectl expose deployment piazza-app --name=piazza-app-public \
  --type=LoadBalancer --port=80 --target-port=8080

https://kubernetes.io/docs/tutorials/configuration/configure-persistent-volume-storage/

kubectl apply -f https://k8s.io/examples/pods/storage/pv-volume.yaml
kubectl get pv task-pv-volume
kubectl get pvc task-pv-claim

pv task-pv-volume
kubectl delete pvc task-pv-claim

kubectl exec -it --root piazza-app-55b75bcb5f-kgjnc -- /bin/bash

###Debugging
kubectl get pods -l app=piazza-app
kubectl logs -l app=piazza-app
kubectl get events
kubectl delete pod piazza-app-55b75bcb5f-kgjnc


Demonstrate:

The deployed API works through the Service address.


A post created through the deployed API is stored successfully.
Deleting the application Pod causes Kubernetes to create a replacement.
The replacement Pod can retrieve the previously stored post.
Updating to a second versioned image succeeds and preserves the data.
The cloud resources are cleaned up after evidence collection.