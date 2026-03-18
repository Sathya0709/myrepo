import os

AWS_ACCESS_KEY_ID     = os.environ.get("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.environ.get("AWS_SECRET_ACCESS_KEY")
AWS_REGION            = os.environ.get("AWS_REGION", "us-east-1")

GITHUB_TOKEN      = os.environ.get("GITHUB_TOKEN")
STRIPE_SECRET_KEY = os.environ.get("STRIPE_SECRET_KEY")
DATABASE_URL      = os.environ.get("DATABASE_URL", "sqlite:///local.db")

APP_ENV   = os.environ.get("APP_ENV", "development")
APP_PORT  = int(os.environ.get("APP_PORT", "8000"))
APP_DEBUG = os.environ.get("APP_DEBUG", "false").lower() == "true"

def get_api_key(service_name):
    key = os.environ.get(service_name.upper() + "_API_KEY")
    if not key:
        raise EnvironmentError("Missing: " + service_name.upper() + "_API_KEY")
    return key