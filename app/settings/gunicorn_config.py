from decouple import config as cfg

bind = f'{cfg("GUNICORN_SOURCE_IP", cast=str)}:{cfg("GUNICORN_LOCAL_PORT", cast=int)}'
workers=cfg("GUNICORN_WORKERS", cast=int)
worker_class="uvicorn.workers.UvicornWorker"
graceful_timeout=cfg("GUNICORN_GRACEFUL_TIMEOUT")