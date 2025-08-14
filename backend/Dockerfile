FROM python:3.12

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /code

COPY requirements.txt /code
RUN python -m venv /py && \
    /py/bin/pip install --upgrade pip && \
    adduser --disabled-password --no-create-home django-user && \
    /py/bin/pip install --no-cache-dir -r requirements.txt

ENV PATH="/py/bin:$PATH"

COPY . /code/

USER django-user

CMD ["daphne", "-b", "0.0.0.0", "-p", "8000", "backend.asgi:application"]