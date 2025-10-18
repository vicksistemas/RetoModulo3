import time
from collections import defaultdict

RATE_LIMIT = 5  # intentos
WINDOW = 60     # segundos
attempts = defaultdict(list)

def is_allowed(username: str) -> bool:
    now = time.time()
    attempts[username] = [t for t in attempts[username] if now - t < WINDOW]
    if len(attempts[username]) < RATE_LIMIT:
        attempts[username].append(now)
        return True
    return False
