from sqlalchemy import create_engine
from app.config.settings import Settings

DATABASE_URL = (
    f"postgresql://{Settings.DB_USER}:{Settings.DB_PASSWORD}"
    f"@{Settings.DB_HOST}:{Settings.DB_PORT}/{Settings.DB_NAME}"
)

engine = create_engine(DATABASE_URL)