Copy the repository into a new directory and move into it
```commandline
git clone https://github.com/oluwadara-o/cc_piazza_2026.git -d 1 piazza-app
cd piazza-app
```

Update the JWT_SECRET in the .env file. You may use the .env.example file as a template and then run

mv .env.example .env
For the demonstration, an incomplete piazza application was used.

```commandline
docker build -f docker/Dockerfile -t piazza-api:1 .
```

#TO run:
```commandline
docker run -d --name piazza-container -p 80:8000 --env-file .env \
   --mount type=volume,source=piazza-data,target=/data \
   piazza-api:1
```
