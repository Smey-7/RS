FROM python:3.12-slim

COPY fastapi/ fastaaip/

WORKDIR /

RUN pip3 install fastapi[standard]

EXPOSE 8000

CMD ["fastapi", "run", "fastapi/main.py"]

