FROM python:3.9-slim

RUN apt-get update && \
    apt-get install -y default-jre && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

RUN pip install --no-cache-dir pyspark

RUN mkdir -p /content

COPY ["titanic (1).csv", "/content/titanic (1).csv"]

COPY titanic_analysis.py .

CMD ["python", "titanic_analysis.py"]