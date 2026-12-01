# bechdel-front
Frontend with streamlit for Bechdel project @ lewagon

## Prerequisites
````sh
source .venv/bin/activate
uv sync
````

### Streamlit secrets
Create a file in .streamlit like follows
Replace ``xxxxxxx`` by the value of the production server, it should **NOT** end with "/"

````sh
mkdir -p .streamlit
echo API_URL=\"https://xxxxxxx\" > .streamlit/secrets.toml
````

## Quickstart
Start streamlit local :
````sh
make run-app
````

Then browse to http://localhost:8501/ to see the frontend
