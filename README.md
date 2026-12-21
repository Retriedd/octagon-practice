# Octagon practice

## Как запустить API
1. WSL: `sudo service postgresql start`
2. `cd ~/projects/octagon-practice`
3. `source venv/bin/activate`
4. `python3 -m app.init_db`
5. `uvicorn app.main:app --reload`
6. Swagger: http://127.0.0.1:8000/docs
