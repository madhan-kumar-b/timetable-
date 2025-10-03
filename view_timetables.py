"""
Simple HTTP Server to view the generated timetables
Run this script and open http://localhost:8000 in your browser
"""

import http.server
import socketserver
import webbrowser
import os

PORT = 8000

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.getcwd(), **kwargs)

def start_server():
    print(f"🌐 Starting web server on port {PORT}...")
    print(f"📁 Serving files from: {os.getcwd()}")
    
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"✅ Server ready! Open your browser and go to:")
        print(f"   🔗 http://localhost:{PORT}")
        print(f"   🔗 http://localhost:{PORT}/index.html (Master Overview)")
        print(f"   🔗 http://localhost:{PORT}/session_A_timetable.html")
        print(f"   🔗 http://localhost:{PORT}/session_B_timetable.html")
        print(f"   🔗 http://localhost:{PORT}/session_C_timetable.html")
        print("\n⭐ Press Ctrl+C to stop the server")
        print("-" * 60)
        
        try:
            # Try to open the browser automatically
            webbrowser.open(f'http://localhost:{PORT}')
        except:
            pass
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Server stopped.")

if __name__ == "__main__":
    start_server()