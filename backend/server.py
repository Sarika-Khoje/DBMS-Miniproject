from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from db import students_collection, attendance_collection


class MyServer(BaseHTTPRequestHandler):

    # ✅ Handle CORS preflight requests
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.end_headers()

    # ✅ GET request
    def do_GET(self):
        if self.path == "/students":
            try:
                students = list(students_collection.find({}, {"_id": 0}))
                print("Fetched students:", students)

                self.send_response(200)
                self.send_header("Content-type", "application/json")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()

                self.wfile.write(json.dumps(students).encode())

            except Exception as e:
                print("Error:", e)
                self.send_response(500)
                self.end_headers()

    # ✅ POST request
    def do_POST(self):
        try:
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data)

            print("Received:", data)

            # ➤ ADD STUDENT
            if self.path == "/add_student":

                if not data.get("name") or not data.get("roll"):
                    self.send_response(400)
                    self.send_header("Access-Control-Allow-Origin", "*")
                    self.end_headers()
                    self.wfile.write(b"Fields cannot be empty")
                    return

                students_collection.insert_one(data)

                self.send_response(200)
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(b"Student added")

            # ➤ DELETE STUDENT
            elif self.path == "/delete_student":

                roll = data.get("roll")
                result = students_collection.delete_one({"roll": roll})

                self.send_response(200)
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()

                if result.deleted_count > 0:
                    self.wfile.write(b"Student deleted")
                else:
                    self.wfile.write(b"Student not found")

        except Exception as e:
            print("Error:", e)
            self.send_response(500)
            self.end_headers()


# ✅ Run server
def run():
    server_address = ('', 5000)
    httpd = HTTPServer(server_address, MyServer)
    print("✅ Server running on http://localhost:5000")
    httpd.serve_forever()


if __name__ == "__main__":
    run()