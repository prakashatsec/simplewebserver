from http.server import HTTPServer, SimpleHTTPRequestHandler

host = "127.0.0.1"
port = 8000

server = HTTPServer((host, port), SimpleHTTPRequestHandler)

print("Simple Web Server Started!")
print("Server running at http://127.0.0.1:8000")
print("Press CTRL + C to stop the server")

server.serve_forever()