FROM python:3.12-slim

WORKDIR /workspace

COPY chatgpt-plugin/requirements.lock chatgpt-plugin/requirements.lock
RUN python -m pip install --no-cache-dir -r chatgpt-plugin/requirements.lock

COPY SKILL.md CHECK.md Rules-SKILL.yaml Rules-CHECK.yaml ./
COPY chatgpt-plugin/config/params.yaml chatgpt-plugin/config/params.yaml
COPY chatgpt-plugin chatgpt-plugin

EXPOSE 8000

CMD ["uvicorn", "main:app", "--app-dir", "/workspace/chatgpt-plugin/app", "--host", "0.0.0.0", "--port", "8000"]
