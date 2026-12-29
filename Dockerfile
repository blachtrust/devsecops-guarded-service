FROM python:3.12-slim
WORKDIR /app
RUN useradd --uid 10001 --no-create-home appuser
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py policy_auditor.py ./
USER 10001
CMD ["python", "app.py"]
