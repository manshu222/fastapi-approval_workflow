FROM redhat/ubi9-minimal:latest as base

RUN microdnf update -y && \
    microdnf upgrade -y && \
    microdnf install python3.12 python3.12-pip -y && \
    microdnf clean all

RUN groupadd -g 1001 mygroup && \
    useradd -u 1001 -g 1001 -m myuser

COPY ./app /home/myuser/app/

RUN chown -R myuser:mygroup /home/myuser/app

USER myuser

WORKDIR /home/myuser/app

RUN pip3.12 install --no-cache-dir --user -r /home/myuser/app/requirements.txt

ENTRYPOINT [ "python3.12", "-m", "gunicorn", "main:app", "--config", "settings/gunicorn_config.py", "--reload" ]