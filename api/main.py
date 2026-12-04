from fastapi import FastAPI

# from api.config import Settings

# get_settings = Settings()

# db_url = getattr(get_settings, "DATABASE_URL", None)  # Accessing the DATABASE_URL from settings

app = FastAPI(
    title="Hyderabad Food Finder",
)


@app.get("/helloworld")
def hello_world():
    return {"status": "Hello World!"}


@app.get("/healthz")
def health_check():
    return {"status": "ok"}
