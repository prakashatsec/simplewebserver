# EX01 Developing a Simple Webserver
## Date:08-12-2026

## AIM:
To develop a simple webserver to serve html pages and display the Windows Specifications of your Laptop.

## DESIGN STEPS:
### Step 1: 
HTML content creation.

### Step 2:
Design of webserver workflow.

### Step 3:
Implementation using Python code.

### Step 4:
Import the necessary modules.

### Step 5:
Define a custom request handler.

### Step 6:
Start an HTTP server on a specific port.

### Step 7:
Run the Python script to serve web pages.

### Step 8:
Serve the HTML pages.

### Step 9:
Start the server script and check for errors.

### Step 10:
Open a browser and navigate to http://127.0.0.1:8000 (or the assigned port).

## PROGRAM:
~~~

index.html

<!DOCTYPE html>
<html>
<head>
    <title>TCP/IP Protocols</title>
</head>
<body>
    <h1>Simple Web Server</h1>

    <h2>Student Details</h2>
    <p>Name: Prakash kumar
    </p>
    <p>Register Number: 260018956</p>

    <h2>TCP/IP Protocol Suite</h2>
    <ul>
        <li>HTTP - Hypertext Transfer Protocol</li>
        <li>FTP - File Transfer Protocol</li>
        <li>TCP - Transmission Control Protocol</li>
        <li>UDP - User Datagram Protocol</li>
        <li>IP - Internet Protocol</li>
        <li>DNS - Domain Name System</li>
        <li>SMTP - Simple Mail Transfer Protocol</li>
    </ul>
</body>
</html>

server.py

from http.server import HTTPServer, SimpleHTTPRequestHandler

host = "127.0.0.1"
port = 8000

server = HTTPServer((host, port), SimpleHTTPRequestHandler)

print("Simple Web Server Started!")
print("Server running at http://127.0.0.1:8000")
print("Press CTRL + C to stop the server")

server.serve_forever()

~~~

## OUTPUT:

![alt text](<Screenshot 2026-12-08 144628.png>)
## RESULT:
The program for implementing simple webserver is executed successfully.
