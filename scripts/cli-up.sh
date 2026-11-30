#!/usr/bin/env bash
set -euo pipefail

docker network create --driver bridge \
  --subnet 172.28.0.0/24 --gateway 172.28.0.1 lab1-net

docker build -t lab1-app:1.0 ./app

docker run -d --name db    --network lab1-net --ip 172.28.0.10 redis:7.4-alpine
docker run -d --name app   --network lab1-net --ip 172.28.0.20 lab1-app:1.0
docker run -d --name proxy --network lab1-net --ip 172.28.0.30 -p 8080:80 \
  -v "$PWD/nginx/nginx.conf:/etc/nginx/conf.d/default.conf:ro" nginx:1.27-alpine

docker ps --format 'table {{.Names}}\t{{.Image}}\t{{.Ports}}\t{{.Status}}'
