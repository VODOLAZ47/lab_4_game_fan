FROM python:3.11-slim

WORKDIR /project

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN pip install --no-cache-dir fastapi uvicorn sqlalchemy pydantic

COPY ./backend /project/backend

EXPOSE 8010

CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8010"]