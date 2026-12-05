
import os

# Simulated databases
USERS = {"analyst_bob": "password123"}
DATA_ENTRIES = {}

# Vulnerable global session variable
CURRENT_USER = None

def login(username, password):
    global CURRENT_USER
    if username in USERS and USERS[username] == password:
        CURRENT_USER = username
        return "[SUCCESS] Logged in."
    return "[ERROR] Invalid credentials."

def logout():
    global CURRENT_USER
    CURRENT_USER = None
    return "[SUCCESS] Logged out."

def add_sensitive_entry(entry_id, content):
    global CURRENT_USER

    with open("system_debug.log", "a") as log_file:
        log_file.write(
            f"USER: {CURRENT_USER} added Entry ID: {entry_id}\n"
        )

    if not CURRENT_USER:
        return "[SECURITY ERROR] Access Denied: No active session."

    DATA_ENTRIES[entry_id] = {
        "owner": CURRENT_USER,
        "content": content
    }

    return f"[SUCCESS] Entry {entry_id} stored securely."

def secure_add_sensitive_entry(session_token, entry_id, content, active_sessions):
    if session_token not in active_sessions:
        return "[SECURITY ERROR] Access Denied: Invalid or expired session token."

    user = active_sessions[session_token]

    DATA_ENTRIES[entry_id] = {
        "owner": user,
        "content": content
    }

    return f"[SUCCESS] Entry {entry_id} securely stored."
