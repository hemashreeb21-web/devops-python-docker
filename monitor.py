import os
import datetime
import socket
import sys
import getpass

def main():
    print("---- SYSTEM INFO ----")
    
    # Date & Time
    now = datetime.datetime.now()
    print(f"Date & Time: {now.strftime('%Y-%m-%d %H:%M')}")
    
    # Hostname
    hostname = socket.gethostname()
    print(f"Hostname: {hostname}")
    
    # Python Version
    python_version = sys.version.split()[0]
    print(f"Python Version: {python_version}")
    
    # Current User
    try:
        user = getpass.getuser()
    except KeyError:
        # In some docker containers with missing user info, fallback to UID
        user = str(os.getuid()) if hasattr(os, 'getuid') else 'unknown'
    print(f"Current User: {user}")
    
    # Files in Directory
    files = os.listdir('.')
    print("Files in Directory:")
    for file in files:
        print(f"- {file}")
        
    # Total Files
    print(f"Total Files: {len(files)}")
    
    # Accept user input
    user_input = input("\nEnter some input to proceed: ")
    print(f"You entered: {user_input}")

if __name__ == "__main__":
    main()
