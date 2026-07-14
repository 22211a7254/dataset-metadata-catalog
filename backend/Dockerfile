FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y ca-certificates

COPY requirements.txt .

RUN pip install --upgrade pip

RUN pip install --no-cache-dir --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]