import hashlib

# Simple in-memory database (replace with real DB in production)
users = {"admin": hashlib.sha256("admin123".encode()).hexdigest()}

def hash_password(password: str) -> str:
    """Convert plain password to hashed version."""
    return hashlib.sha256(password.encode()).hexdigest()

def validate_user(username: str, password: str) -> bool:
    """Check if user exists and password is correct."""
    return users.get(username) == hash_password(password)

def register_user(username: str, password: str) -> bool:
    """Register a new user (returns False if already exists)."""
    if username in users:
        return False
    users[username] = hash_password(password)
    return True


