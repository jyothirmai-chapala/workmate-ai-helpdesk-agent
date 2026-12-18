FROM python:3.11-slim
WORKDIR /workspace
COPY backend/requirements.txt ./backend/requirements.txt
RUN pip install --no-cache-dir -r backend/requirements.txt
COPY backend/app ./backend/app
COPY backend/mcp_server ./backend/mcp_server
COPY backend/tests ./backend/tests
COPY backend/pytest.ini ./backend/pytest.ini
COPY data ./data
ENV PYTHONPATH=/workspace/backend
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--app-dir", "/workspace/backend", "--host", "0.0.0.0", "--port", "8000"]
