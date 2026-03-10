#!/usr/bin/env bash
set -e
branch=${1:-dev}
git fetch origin
git checkout "$branch"
git pull origin "$branch"
python3 consul/ingest/listener.py --log Lua.log
