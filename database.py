

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-65c11ace4e8049a98f5aabf43c66de73-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzAxMDIwNzgsInAiOnsicm9hIjp7Im5zIjpbIjk4NzJhZmUxLTE3ZDEtNDRlMy1iNDQ2LWY4NWI0OGJhYmFkNSJdfSwicnciOnsibnMiOlsiOTg3MmFmZTEtMTdkMS00NGUzLWI0NDYtZjg1YjQ4YmFiYWQ1Il19fSwicmlkIjoiMmQ4MzJmYTQtNjE0NC00YTQ0LTk0ZTQtYmNlMmY2YTJmNjJkIn0.C6i5W5N38x00RfefHUtJxJCH074rSepGYcWfplfsuqAXRiHkHCeqBNmsTx7UYiq2r_M9hb_jyVMkX9ErwOA_CA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

