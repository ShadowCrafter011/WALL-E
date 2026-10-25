FROM python:3.12

RUN apt-get update && \
    apt-get install ffmpeg -y --no-install-recommends

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

WORKDIR /walle

COPY . .

RUN useradd walle
USER walle

CMD ["python3", "main.py"]
