# 🔐 PAM Authentication + 🤖 LLM Inference API

## 1. Overview
This project combines two distinct but complementary components:
- **PAM REST API**: A simple authentication microservice using Linux PAM (Pluggable Authentication Modules).
- **LLM Inference API**: A Python-based FastAPI wrapper around a local LLM (TinyLLaMA) using `llama.cpp`.

Together, they demonstrate both identity verification and language model inference on a local machine without relying on external cloud services.

---

## 2. Project Structure
```
hello-python-/
├── app.py                  # Entry point (for PAM)
├── pam_api.py              # PAM authentication Flask app
├── dto/                    # Placeholder for request/response schemas (if any)
├── hello.py                # Miscellaneous script
├── main/                   
│   ├── main_api.py         # FastAPI endpoint for LLM
│   └── app.py              # Legacy entry point
├── deployment/             # Deployment scripts
│   ├── run.sh              # Starts PAM API
│   └── test.sh             # Tests PAM API
├── llama-models/           # LLM model folder
│   ├── tinyllama.gguf      # LLaMA model file
│   └── test_llama.py       # Script to test LLM directly
├── requirements.txt        # Python dependencies
├── Dockerfile              # (Optional) container build
└── README.md               # This file
```

---

## 3. 🔐 PAM REST API
### Description
A simple Flask server exposing a `/authenticate` endpoint to verify Linux system users using PAM.

### Endpoint
`POST /authenticate`
```json
{
  "username": "your_linux_username",
  "password": "your_password"
}
```
**Response:**
```json
{ "authenticated": true }
```

### Run
```bash
bash deployment/run.sh
```

---

## 4. 🤖 LLM Inference API (TinyLLaMA)
### Description
A FastAPI server that loads and runs inference on a local GGUF-format TinyLLaMA model using `llama-cpp-python`.

### Endpoint
`POST /generate`
```json
{
  "prompt": "What is digital diplomacy?"
}
```
**Response:**
```json
{
  "response": "Digital diplomacy is..."
}
```

### Run
Activate your venv and launch with:
```bash
cd ~/hello-python-/main
uvicorn main_api:app --reload
```

> Note: The model file `tinyllama.gguf` must be located at the root of `hello-python-/main/` or specify the correct path.

---

## 5. Combined Use (Optional)
While both APIs are separate, future versions may:
- Use PAM-auth to restrict access to the LLM endpoint.
- Maintain session-based access control.

---

## 6. Installation
### Dependencies
```bash
sudo apt update && sudo apt install python3-dev libpam0g-dev
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

### llama.cpp (C++ backend)
```bash
git clone https://github.com/ggerganov/llama.cpp.git
cd llama.cpp
make
```

### Install llama-cpp-python
```bash
pip install llama-cpp-python
```

---

## 7. Test Examples
### Test PAM Auth
```bash
bash deployment/test.sh
```

### Test LLM Directly
```bash
cd llama-models
python test_llama.py
```

---

## 8. Author / Contact
This integration was built as part of a mentorship program for deploying secure and self-hosted AI services.

---

> ✅ All components tested on Ubuntu 24.04 LTS with Intel i5, 4GB RAM (VirtualBox).

