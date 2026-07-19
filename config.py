import os

# Server configurations
HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", "8080"))
DEBUG = os.getenv("DEBUG", "True").lower() == "true"

# Datastore kind names
VARIABLES_KIND = os.getenv("VARIABLES_KIND", "KeyValueDB")

# Query parameters
PARAM_KEY = os.getenv("PARAM_KEY", "name")
PARAM_VALUE = os.getenv("PARAM_VALUE", "value")

# Plain text response templates
NOT_EXIST_MSG = os.getenv("NOT_EXIST_MSG", "None")
PARAM_KEY_IS_REQUIRED_MSG = os.getenv("PARAM_KEY_IS_REQUIRED_MSG", f"Parameter {PARAM_KEY} is required")
PARAM_VALUE_IS_REQUIRED_MSG = os.getenv("PARAM_VALUE_IS_REQUIRED_MSG", f"Parameter {PARAM_VALUE} is required")
