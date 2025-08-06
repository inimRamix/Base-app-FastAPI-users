FROM python:3.13-alpine
WORKDIR /fastapi-app
COPY requirements.txt /temp/requirements.txt
RUN pip install -r /temp/requirements.txt
COPY . .
#CMD ["gunicorn", "main:main_app", "--workers", "1", "--worker-class", "uvicorn.workers.UvicornWorker", "--bind", "0.0.0.0:8000"]
CMD ["python", "run_main.py"]
#CMD ["chmod", "+x", "./run"]
#CMD ["./run"]