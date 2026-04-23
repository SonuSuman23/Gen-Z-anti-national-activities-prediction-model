import subprocess
import threading
import time
import webbrowser

def run_flask():
    exec(open('app.py').read())

def run_frontend():
    time.sleep(2)  # Wait for Flask to start
    webbrowser.open('http://localhost:3000')
    subprocess.run(['python', '-m', 'http.server', '3000'])

if __name__ == '__main__':
    flask_thread = threading.Thread(target=run_flask)
    flask_thread.start()
    
    frontend_thread = threading.Thread(target=run_frontend)
    frontend_thread.start()