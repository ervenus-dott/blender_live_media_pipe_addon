_needs_reload = "bpy" in locals()

import bpy
import threading
import http.server
import socketserver

PORT = 1800

print("does have internet?", bpy.app.online_access)
if _needs_reload:
    # import importlib
    # module1 = importlib.reload(module1)
    # module2 = importlib.reload(module2)
    # module3 = importlib.reload(module3)
    server.shutdown()
    print("Add-on Reloaded")


Handler = http.server.SimpleHTTPRequestHandler

def make_server (): 
    server = http.server.HTTPServer(('localhost', PORT), Handler)
    print("serving at port", PORT)
    return server

server = make_server()

  
bl_info = {
    "name": "My Test Add-on",
    "blender": (2, 80, 0),
    "category": "Object",
}
def register():
    print("Hello World")
    threading.Thread(target=server.serve_forever, daemon=True).start()
def unregister():
    print("Goodbye World")
    server.shutdown()