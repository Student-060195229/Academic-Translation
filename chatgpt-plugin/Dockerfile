FROM python:3.12-slim

WORKDIR /workspace

COPY chatgpt-plugin/requirements.txt chatgpt-plugin/requirements.txt
RUN python -m pip install --no-cache-dir -r chatgpt-plugin/requirements.txt

COPY SKILL.md CHECK.md Rules-SKILL.yaml Rules-CHECK.yaml ./
COPY chatgpt-plugin chatgpt-plugin

EXPOSE 8000

CMD ["uvicorn", "main:app", "--app-dir", "/workspace/chatgpt-plugin/app", "--host", "0.0.0.0", "--port", "8000"]
