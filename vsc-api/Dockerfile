# This Dockerfile must be built from the parent directory so it has access to all the python packages

FROM python:3.14 AS builder

WORKDIR /usr/src/app

RUN python3 -m venv /venv
ENV PATH="/venv/bin:$PATH"

RUN pip install --upgrade pip

COPY . .
RUN pip install --no-cache-dir villas-semantic-configuration/
RUN pip install --no-cache-dir vsc-api/


FROM python:3.14 AS test_runner
WORKDIR /tmp
COPY --from=builder /venv /venv
COPY --from=builder /usr/src/app/villas-semantic-configuration/tests vsc-tests
COPY --from=builder /usr/src/app/vsc-api/tests vsc-api-tests
ENV PATH=/venv/bin:$PATH

# install test dependencies
RUN pip install pytest

# run tests
RUN pytest vsc-tests
RUN pytest vsc-api-tests


FROM python:3.14 AS service
WORKDIR /root/app/site-packages
COPY --from=builder /venv /venv
ENV PATH=/venv/bin:$PATH
ENTRYPOINT uvicorn --host 0.0.0.0 --port 8080 vsc_api.main:app
