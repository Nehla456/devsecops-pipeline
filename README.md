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

## Questions and answers

Questions that came up while I built this project, with the answers.

### Secret scanning

#### How does the pre-commit hook find a secret and block the commit?

1. `git commit` runs the script in `.git/hooks/pre-commit` before it creates the commit.
2. The hook runs `git diff --cached`, which prints only the staged changes.
3. The pipe (`|`) sends that text to Betterleaks, which compares it with rules for known secrets. For example, a GitHub token is `ghp_` followed by 36 characters.
4. Betterleaks exits with code 0 if it finds nothing and code 1 if it finds a secret.
5. Git creates the commit only if the hook exits with code 0. Any other code cancels it.

Betterleaks finds the secret, the exit code carries the result, and Git blocks the commit.

#### How did the script get into `.git/hooks`?

`pre-commit install` puts it there. `pip install -r requirements-dev.txt` only installs the tool. Git does not share the `.git` folder, so everyone who clones the repo must run `pre-commit install` once.

#### Why does the hook use `pipefail`?

Normally, a pipe returns only the exit code of its last command. If `git diff` crashed, Betterleaks would receive no text, find nothing and return 0. The hook would pass without scanning anything. With `pipefail`, a failure in any part of the pipe fails the hook.

#### Why scan again in CI if there is already a hook?

A developer can skip the hook with `--no-verify`, or never install it. A CI scan runs on the server, and as a required check it stops the pull request from being merged. By then the secret is already on GitHub, so it must also be revoked and replaced. The CI scan is the next step in this project.

#### How do I know that the hook works?

I staged a file with a fake GitHub token and tried to commit it. The hook reported `github-pat` and hid the value, and Git did not create the commit. A normal commit passed.

## Limitations

- I work alone, so pull requests need no approval. A real team would require at least one reviewer.

## Credits

The project idea comes from Abhishek Veeramalla's video [5 DevOps Projects to build an Impressive profile in 2027](https://www.youtube.com/watch?v=HtHMWR5pzl0).