import os
import sys
import requests

def normalize_url(url: str) -> str:
    url = url.strip().rstrip('/')
    if not url.startswith(('https://', 'http://')):
        raise ValueError('Firebase URL must start with https://')
    return url

def check_firebase(url: str):
    url = normalize_url(url)
    endpoint = url + '/.json'
    try:
        response = requests.get(endpoint, timeout=10)
        print(f'HTTP status: {response.status_code}')
        if response.status_code == 200:
            print('Firebase connection: OK')
            return 0
        if response.status_code in (401, 403):
            print('Firebase is reachable, but database access is denied.')
            print('Check Realtime Database Rules / authentication.')
            return 2
        print('Firebase returned an unexpected response:')
        print(response.text[:500])
        return 3
    except requests.exceptions.Timeout:
        print('Connection failed: request timed out.')
        return 4
    except requests.exceptions.RequestException as exc:
        print(f'Connection failed: {exc}')
        return 5

if __name__ == '__main__':
    firebase_url = os.getenv('FIREBASE_DATABASE_URL') or (sys.argv[1] if len(sys.argv) > 1 else None)
    if not firebase_url:
        print('Usage: python firebase_check.py "https://YOUR_PROJECT-default-rtdb.firebaseio.com"')
        sys.exit(1)
    try:
        sys.exit(check_firebase(firebase_url))
    except ValueError as exc:
        print(f'Input error: {exc}')
        sys.exit(1)
