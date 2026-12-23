_needs_reload = "bpy" in locals()

import bpy
import threading
import http.server
import socketserver
from time import time 
import json

PORT = 1800

print("does have internet?", bpy.app.online_access)
if _needs_reload:
    # import importlib
    # module1 = importlib.reload(module1)
    # module2 = importlib.reload(module2)
    # module3 = importlib.reload(module3)
    server.shutdown()
    print("Add-on Reloaded")


class MediaPipeHTTPHandler(http.server.SimpleHTTPRequestHandler):

    def __init__(self, *args, **kwargs):
        print("Spawned MediaPipeHTTPHandler")
        super().__init__(*args, **kwargs, directory='client')

    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', '0'))
        post_data_bytes = self.rfile.read(content_length)
        post_data_str = post_data_bytes.decode("UTF-8")
        post_data_json = json.loads(post_data_str)
        # print("post body: ", post_data_str)
        index_finger = post_data_json[8]
        if index_finger:
            print("index: ", index_finger)
            # for obj in bpy.data.objects:
            #     print(obj.name)
            bpy.data.objects['Cube'].location[0] = index_finger[0]
            bpy.data.objects['Cube'].location[1] = index_finger[1]
            bpy.data.objects['Cube'].location[2] = index_finger[2]
            # bpy.ops.transform.translate(value=(
            #     index_finger['x'],
            #     index_finger['y'],
            #     index_finger['z'],
            # ))


        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write((json.dumps({
            "success":True,
            "time": int(time()),
        }) +"\n").encode(encoding='utf_8'))

bl_info = {
    "name": "Live Media Pipe",
    "blender": (5, 2, 0),
    "category": "Object",
}

server = None
def register():
    global server
    print("Hello World")
    print("serving at port", PORT)
    server = http.server.HTTPServer(('localhost', PORT), MediaPipeHTTPHandler)
    threading.Thread(target=server.serve_forever, daemon=True).start()


def unregister():
    global server
    server.shutdown()
    print("Goodbye World")