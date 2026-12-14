# Predicción de notas con Docker

Este proyecto empaqueta en una imagen Docker un modelo de regresión lineal de
scikit-learn. Al iniciar el contenedor, `predict.py` carga el modelo guardado
en `linear_regression_model.pkl`, predice una nota según las horas de estudio
indicadas y muestra el resultado en la terminal.

## Requisitos

- Docker instalado y en ejecución.

## Crear la imagen

Desde la carpeta del proyecto, ejecuta:

```bash
docker build -t python-docker-image .
```

El `Dockerfile` usa Python 3.10.12, instala las dependencias de
`requirements.txt` y copia los archivos del proyecto a `/app` dentro de la
imagen.

## Ejecutar la predicción

```bash
docker run --rm python-docker-image
```

La opción `--rm` elimina automáticamente el contenedor cuando termina el script.
La imagen no se elimina y puedes volver a usarla.

El comando predeterminado de la imagen ejecuta `python predict.py`. Si no se
indica ninguna variable, utiliza `7.0` horas. Para pasar otro valor, define
`STUDY_HOURS` al ejecutar el contenedor:

```bash
docker run --rm -e STUDY_HOURS=8 python-docker-image
```

El valor debe ser un número válido, por ejemplo `8` o `7.5`.

## Ejecutar `test.py`

Para ejecutar el script de prueba en un contenedor separado:

```bash
docker run --rm python-docker-image python test.py
```

Este script imprime un saludo y un ejemplo de suma. No es una suite de pruebas
automatizadas.

## Publicar la imagen en Docker Hub

Inicia sesión y etiqueta la imagen con tu usuario y repositorio:

```bash
docker login
docker tag python-docker-image <usuario>/<repositorio>:<etiqueta>
docker push <usuario>/<repositorio>:<etiqueta>
```

Por ejemplo, reemplaza `<usuario>`, `<repositorio>` y `<etiqueta>` por los
valores de tu cuenta.

## Archivos principales

- `Dockerfile`: define la imagen y el comando que se ejecuta al iniciarla.
- `predict.py`: carga el modelo y realiza una predicción.
- `linear_regression_model.pkl`: modelo serializado utilizado por el script.
- `requirements.txt`: dependencias de Python.
- `test.py`: ejemplo sencillo de ejecución dentro del contenedor.
- `Regression_picle_model.ipynb`: notebook relacionado con el modelo.
