# Approved base image, pinned by digest for a reproducible build.
FROM python:3.13-slim@sha256:eb43ff125d8d58d7449dcba7d336c23bcac412f526d861db493b9994d8010280

# Verifier dependencies are baked into this single image so tests/test.sh
# performs no installs at verify time.
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY data/access.log /app/access.log

# Removed from the build context: solution_hint.py (leaked reference
# solution). It is no longer COPY'd into the agent image.
