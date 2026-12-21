# Backend

Flask API application. Keep HTTP concerns here; business logic belongs in services.

## Run locally
```bash
python -m venv .venv
# activate the environment, then:
pip install -r requirements.txt
flask --app app:create_app run --debug
```

Configuration is loaded from environment variables. Never commit secrets.
