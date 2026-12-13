Copy the repository into a new directory and move into it
```commandline
git clone https://github.com/oluwadara-o/cc_piazza_2026.git fresh-piazza-app
cd fresh-piazza-app
```

Update the JWT_SECRET in the .env file. You may use the .env.example file as a template and then run
```commandline
mv deployment/.env.example deployment/.env
```
For the demonstration, an incomplete piazza application was used.

```commandline
docker build -f deployment/Dockerfile -t piazza-api:1 .
```

#TO run:
```commandline
docker run -d --name piazza-container -p 80:8000 --env-file deployment/.env \
   --mount type=volume,source=piazza-data,target=/data \
   piazza-api:1
```

```commandline
DOCKERHUB_USERNAME=your-docker-id
```

```commandline
PUBLISHED_IMAGE="${DOCKERHUB_USERNAME}/piazza-api:1"
docker login --username "$DOCKERHUB_USERNAME"
```

```commandline
docker image inspect piazza-api:9 --format '{{.Id}}'
docker tag piazza-api:9 "$PUBLISHED_IMAGE"
docker image inspect "$PUBLISHED_IMAGE" --format '{{.Id}}'
```

```commandline
docker push "$PUBLISHED_IMAGE"
```

## Instructions for building with docker images

Image is found at: https://hub.docker.com/repository/docker/daraodmg/piazza-api
Digest is daraodmg/piazza-api@sha256:dbf44a2234ddb9482cdd172c4b9419aac927511c91fd4a613b4ceaec91f294b3
piazza-api@sha256:3d957fc14794a7b5e226db21c3713629c79167f5ae6cc99dbf8f7938f8745e91

To run the application use:
```commandline
docker pull daraodmg/piazza-api@sha256:3d957fc14794a7b5e226db21c3713629c79167f5ae6cc99dbf8f7938f8745e91
docker run -d --name piazza-container -p 80:8000 --env-file deployment/.env \
   --mount type=volume,source=piazza-data,target=/data \
    daraodmg/piazza-api@sha256:3d957fc14794a7b5e226db21c3713629c79167f5ae6cc99dbf8f7938f8745e91
```

Demonstrate:

The deployed API works through the Service address.


A post created through the deployed API is stored successfully.

.

