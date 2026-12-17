# EcoFeed

Share surplus food, locate nearby donations on a map, claim available food and track community impact. A FastAPI server stores listings and claims in MongoDB. The browser interface uses HTML, CSS and JavaScript.

## Local setup

Start MongoDB locally and use Python 3.11 or 3.12 in an activated virtual environment. From the project root, copy .env.example to .env and set SECRET_KEY to a unique random value. Generate one with `python -c "import secrets; print(secrets.token_hex(32))"`.

```sh
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --env-file .env --reload
```

In another terminal at the project root, run the web interface.

```sh
python -m http.server 3000 --bind 127.0.0.1 --directory app/web
```

Open [EcoFeed](http://127.0.0.1:3000) and register an account. Explore the [API documentation](http://127.0.0.1:8000/docs). Keep .env private.
