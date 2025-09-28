from dotenv import load_dotenv
import os
import requests
import socket
import time

# Load environment variables
load_dotenv()
GNEWS_API_KEY = os.getenv('GNEWS_API_KEY')
GNEWS_API_URL = f'https://gnews.io/api/v4/top-headlines?lang=en&max=5&token={GNEWS_API_KEY}'
SOCKET_HOST = 'localhost'
SOCKET_PORT = 9999

# Set up socket server
def start_socket_server():
    s = socket.socket()
    s.bind((SOCKET_HOST, SOCKET_PORT))
    s.listen(1)
    print(f"Socket server started on {SOCKET_HOST}:{SOCKET_PORT}")
    conn, addr = s.accept()
    print(f"Client connected: {addr}")
    while True:
        news = fetch_news()
        if not news:
            print("No news articles available at the moment.")
        else:
            print(f"Fetched {len(news)} articles. Sending to socket...")
        for article in news:
            msg = article['title'] + '\n'
            conn.send(msg.encode('utf-8'))
            print(f"Sent: {msg.strip()}")
        time.sleep(10)  # Fetch every 10 seconds

def fetch_news():
    print("Fetching news...")
    resp = requests.get(GNEWS_API_URL)
    print(f"API Response Status: {resp.status_code}")
    if resp.status_code == 200:
        data = resp.json()
        return data.get('articles', [])
    print("Failed to fetch news.")
    return []

if __name__ == '__main__':
    start_socket_server()
