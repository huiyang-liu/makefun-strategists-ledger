"""Entry point: serves the series page (index.html) locally."""
import http.server
import socketserver

if __name__ == "__main__":
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", 8000), handler) as httpd:
        print("Serving The Strategist's Ledger at http://localhost:8000")
        httpd.serve_forever()
