#!/usr/bin/env bash
docker rm -f proxy app app2 db outsider 2>/dev/null || true
docker network rm lab1-net 2>/dev/null || true
