@echo off
uvicorn app.main:app --reload --host localhost --port 8000 --ssl-keyfile "../certs/key.pem" --ssl-certfile "../certs/cert.pem"