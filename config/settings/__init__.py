import os
from pathlib import Path
import environ

BASE_DIR = Path(__file__).resolve().parent.parent.parent

env = environ.Env()
environ.Env.read_env(BASE_DIR / '.env')

SECRET_KEY = env('SECRET_KEY', default='unsafe-secret-key')
DEBUG = env.bool('DEBUG', default=True)
ACCESS_STRATEGY = env('ACCESS_STRATEGY', default='unsafe')
ENVIRONMENT = env('ENVIRONMENT', default='development')
