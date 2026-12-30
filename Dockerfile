FROM python:3.12-slim

WORKDIR /app
COPY smartcheck_mcp_server.py /app/smartcheck_mcp_server.py

ENV PYTHONUNBUFFERED=1
ENTRYPOINT ["python", "-u", "/app/smartcheck_mcp_server.py"]
