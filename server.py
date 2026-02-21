from http.server import HTTPServer, BaseHTTPRequestHandler

EMAIL = "23f3001526@ds.study.iitm.ac.in"

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        print("Request received")
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(EMAIL.encode())

if __name__ == "__main__":
    print("Starting server...")
    server = HTTPServer(("0.0.0.0", 3000), MyHandler)
    print("Listening on http://0.0.0.0:3000")
    server.serve_forever()
