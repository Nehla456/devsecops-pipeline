# DevSecOps pipeline

A small service catalogue API, built with FastAPI. The goal is a pipeline that checks every change for security problems before it is deployed.


## Why

Security problems are growing, and many start with small mistakes: a password left in the code, an unsafe library or insecure code. I am building this DevSecOps pipeline to find these mistakes automatically and block them before they are deployed.

## Status

This is a personal project, and it is still in progress.

- Done: the app, its unit tests and a non-root Docker image
- Next: secret scanning, then automatic tests on every pull request

## Run it

```bash
docker build -t service-catalogue:dev .
docker run --rm -p 8000:8000 service-catalogue:dev
```

Then open http://127.0.0.1:8000/docs.

## Run the tests

```bash

python -m pip install -r requirements-dev.txt
python -m pytest -v
```

## Limitations

- I work alone, so pull requests need no approval. A real team would require at least one reviewer.

## Credits

The project idea comes from Abhishek Veeramalla's video [5 DevOps Projects to build an Impressive profile in 2027](https://www.youtube.com/watch?v=HtHMWR5pzl0).