from http.server import BaseHTTPRequestHandler, HTTPServer
from routes.router import Router

class RequestHandler(BaseHTTPRequestHandler):

    def _set_headers(self):
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_OPTIONS(self):
        self._set_headers()

    def do_GET(self):
        response = Router.handle(self.path, "GET", None)
        self._set_headers()
        self.wfile.write(response.encode())

    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)

        response = Router.handle(self.path, "POST", body)
        self._set_headers()
        self.wfile.write(response.encode())

    def do_PUT(self):
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)

        response = Router.handle(self.path, "PUT", body)
        self._set_headers()
        self.wfile.write(response.encode())

    def do_DELETE(self):
        response = Router.handle(self.path, "DELETE", None)
        self._set_headers()
        self.wfile.write(response.encode())


def run():
    server_address = ("", 8000)
    httpd = HTTPServer(server_address, RequestHandler)
    print("Server running on port 8000...")
    httpd.serve_forever()

run()
