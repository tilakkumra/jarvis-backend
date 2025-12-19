import os
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


def create_user(name, email, password):
    return supabase.table("users").insert({
        "name": name,
        "email": email,
        "password": password
    }).execute()


def login_user(email, password):
    res = supabase.table("users") \
        .select("*") \
        .eq("email", email) \
        .eq("password", password) \
        .execute()

    return res.data[0] if res.data else None
