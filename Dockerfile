FROM python:3.12-alpine
RUN apk upgrade --no-cache
WORKDIR /app
COPY app.py .
USER 65534
EXPOSE 8080
CMD ["python", "app.py"]
