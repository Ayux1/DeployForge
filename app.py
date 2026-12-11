from http.server import BaseHTTPRequestHandler, HTTPServer

def response(path):
    return (200, b'OK') if path == '/health' else (200, b'DeployForge') if path == '/' else (404, b'Not found')

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, body = response(self.path)
        self.send_response(status)
        self.end_headers()
        self.wfile.write(body)

if __name__ == '__main__':
    HTTPServer(('0.0.0.0', 8080), Handler).serve_forever()
