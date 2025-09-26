#!/bin/bash

# Usage: ./test.sh <username> <password>

USERNAME=$1
PASSWORD=$2

if [ -z "$USERNAME" ] || [ -z "$PASSWORD" ]; then
  echo "Usage: ./test.sh <username> <password>"
  exit 1
fi

echo "Testing login with username=$USERNAME password=$PASSWORD"

curl -X POST http://127.0.0.1:5000/login \
     -H "Content-Type: application/json" \
     -d "{\"username\":\"$USERNAME\", \"password\":\"$PASSWORD\"}"

