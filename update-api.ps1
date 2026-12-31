docker build -t my-fastapi-app .

if ($LASTEXITCODE -eq 0) {
    docker rm -f api
    docker run -d --name api --network mynetwork --env-file .env -p 8000:8000 my-fastapi-app
}