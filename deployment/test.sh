#!/bin/bash


USERNAME="ilknur"
PASSWORD="1573Aynas."

echo "[INFO] Sending request to PAM REST API..."

RESPONSE=$(curl -s -X POST http://localhost:5000/api/auth \
-H "Content-Type: application/json" \
-d "{\"username\": \"$USERNAME\", \"password\": \"$PASSWORD\"}")

echo "[INFO] Response from server:"
echo "$RESPONSE"

