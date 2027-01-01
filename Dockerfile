# Portable cross-OS container for HumanMiRNomeAtlas (v3.0.0)
# Serves the dynamic Web Workbench & REST API v3 on http://localhost:8000 and provides
# immediate access to humanmirnome-query, humanmirnome-simulate, and humanmirnome-profiler
# without installing any host software.
#
# Build:  docker build -t humanmirnomeatlas:3.0.0 .
# Web UI: docker run --rm -p 8000:8000 humanmirnomeatlas:3.0.0
# CLI:    docker run --rm humanmirnomeatlas:3.0.0 humanmirnome-query hsa-miR-130a-3p --target TGFBR1

FROM python:3.12-slim

WORKDIR /app
COPY . /app

RUN pip install --no-cache-dir --no-build-isolation -e .

EXPOSE 8000

CMD ["python3", "-m", "http.server", "8000", "--directory", "docs"]
