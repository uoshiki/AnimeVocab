import http.server
import socketserver
import urllib.request
import urllib.error
import json
import urllib.parse

PORT = 8000

class ProxyHandler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        # 代理 Nadeshiko 视频请求
        if self.path == '/proxy/nadeshiko':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            auth_header = self.headers.get('Authorization')
            
            req = urllib.request.Request(
                'https://api.nadeshiko.co/v1/search',
                data=post_data,
                headers={'Content-Type': 'application/json', 'Authorization': auth_header},
                method='POST'
            )
            try:
                with urllib.request.urlopen(req) as response:
                    self.send_response(200)
                    self.send_header('Content-Type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    self.wfile.write(response.read())
            except urllib.error.HTTPError as e:
                self.send_response(e.code)
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(e.read())
            except Exception as e:
                self.send_response(500)
                self.end_headers()

    def do_GET(self):
        # 代理 MyMemory 翻译请求
        if self.path.startswith('/proxy/translate'):
            query = urllib.parse.urlparse(self.path).query
            url = f'https://api.mymemory.translated.net/get?{query}'
            try:
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req) as response:
                    self.send_response(200)
                    self.send_header('Content-Type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    self.wfile.write(response.read())
            except Exception as e:
                self.send_response(500)
                self.end_headers()
        else:
            super().do_GET()

# 启动服务器
print("==============================================")
print("✅ 代理服务器已启动！")
print("👉 请在浏览器中打开：http://localhost:8000/index.html")
print("⚠️ 注意：千万不要双击打开 HTML 文件！必须通过上面的网址！")
print("==============================================")

with socketserver.TCPServer(("", PORT), ProxyHandler) as httpd:
    httpd.serve_forever()