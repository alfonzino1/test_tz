from http.server import HTTPServer, BaseHTTPRequestHandler

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Отправляем успешный статус 200 OK
        self.send_response(200)
        self.send_header('Content-type', 'text/plain; charset=utf-8')
        self.end_headers()
        # Ответ, который жестко прописан в условиях проверки ТЗ
        self.wfile.write(b"Hello from Effective Mobile!")

def run(server_class=HTTPServer, handler_class=SimpleHandler, port=8080):
    # Слушаем на всех интерфейсах внутри контейнера
    server_address = ('0.0.0.0', port)
    httpd = server_class(server_address, handler_class)
    print(f"Backend запущен и слушает порт {port}...")
    httpd.serve_forever()

if __name__ == '__main__':
    run()