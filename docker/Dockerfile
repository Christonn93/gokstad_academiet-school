# JupyterLab with widgets + pdf tooling
FROM jupyter/minimal-notebook:python-3.11

USER root
RUN apt-get update && apt-get install -y --no-install-recommends \
    git curl build-essential \
 && rm -rf /var/lib/apt/lists/*

USER ${NB_UID}

# Core Python deps for your notebook dashboard and scripts
RUN pip install --no-cache-dir \
    ipywidgets==8.1.8 \
    jupyterlab_widgets==3.0.16 \
    nbformat==5.10.4 \
    nbconvert==7.16.6 \
    pdfminer.six==20231228 \
    watchdog==6.0.0

# --- Add startup script as root ---
USER root
COPY docker/start-jupyter /usr/local/bin/start-jupyter
RUN sed -i 's/\r$//' /usr/local/bin/start-jupyter && chmod 755 /usr/local/bin/start-jupyter
USER ${NB_UID}

WORKDIR /workspace
EXPOSE 8888

CMD ["/usr/local/bin/start-jupyter"]
