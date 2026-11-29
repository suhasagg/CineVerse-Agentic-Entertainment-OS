FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg && rm -rf /var/lib/apt/lists/* && useradd -m -u 10001 cineverse && mkdir /data && chown cineverse:cineverse /data
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py montage.py ./
COPY bundled_media ./bundled_media
COPY static ./static
COPY agents ./agents
COPY memory ./memory
COPY integrations ./integrations
COPY docs/MEDIA_MANIFEST.json docs/COVER_MAP.json ./docs/
ENV HOST=0.0.0.0 PORT=8000 CINEVERSE_DATA=/data PYTHONUNBUFFERED=1 CINEVERSE_REQUIRE_LANGGRAPH=1
USER cineverse
EXPOSE 8000
CMD ["python","app.py"]
