FROM python:3.12-slim

WORKDIR /ci

COPY pyproject.toml uv.lock ./

RUN pip install uv

RUN uv sync --frozen

COPY calculator.py .

CMD [ "uv", "run", "python", "calculator.py" ]