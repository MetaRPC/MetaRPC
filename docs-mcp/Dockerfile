# Local stdio MCP server with the offline MetaRPC API reference. No network access is needed at run time.
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY lookup.py catalog.json sdks.json languages.json ./
USER nobody
ENTRYPOINT ["python", "-I", "lookup.py", "--stdio"]
