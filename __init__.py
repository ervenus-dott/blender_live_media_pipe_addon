_needs_reload = "bpy" in locals()

import bpy
import threading
import http.server
import socketserver
from time import time 
import json

bl_info = {
    "name": "Live Media Pipe",
    "blender": (5, 2, 0),
    "category": "Object",
}
is_recording = False
class MEDIAPIPE_OT_start_recording(bpy.types.Operator):
    bl_idname = "live_media_pipe.start_recording"
    bl_label = "Start Recording"
    bl_description = "Starts recording live MediaPipe data to the timeline"

    def execute(self, context):
        self.report({'INFO'}, "Recording Started!")
        is_recording = True
        print("Recording started", is_recording)
        return {'FINISHED'}

class MEDIAPIPE_OT_stop_recording(bpy.types.Operator):
    bl_idname = "live_media_pipe.stop_recording"
    bl_label = "Stop Recording"
    bl_description = "Stops the live recording of MediaPipe data to the timeline"

    def execute(self, context):
        self.report({'INFO'}, "Recording Stopped!")
        is_recording = False
        print("Recording stopped", is_recording)
        return {'FINISHED'}


class MEDIAPIPE_PT_recorder(bpy.types.Panel):
    bl_label = "MediaPipe Recorder"
    bl_idname = "MEDIAPIPE_PANEL_recorder"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'MediaPipe Recorder'

    def draw(self, context):
        layout = self.layout
        layout.operator("live_media_pipe.start_recording")
        layout.operator("live_media_pipe.stop_recording")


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
            if is_recording:
                # Insert a keyframe for current UI-active property.
                bpy.context.scene.time_jump_unit = 'FRAME'
                bpy.ops.screen.time.jump()
                bpy.ops.anim.keyframe_insert_button(all=True)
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

server = None
def register():
    bpy.utils.register_class(MEDIAPIPE_OT_start_recording)
    bpy.utils.register_class(MEDIAPIPE_OT_stop_recording)
    bpy.utils.register_class(MEDIAPIPE_PT_recorder)
    global server
    print("Hello World")
    print("serving at port", PORT)
    server = http.server.HTTPServer(('localhost', PORT), MediaPipeHTTPHandler)
    threading.Thread(target=server.serve_forever, daemon=True).start()


def unregister():
    bpy.utils.unregister_class(MEDIAPIPE_PT_recorder)
    bpy.utils.unregister_class(MEDIAPIPE_OT_start_recording)
    bpy.utils.unregister_class(MEDIAPIPE_OT_stop_recording)
    global server
    server.shutdown()
    print("Goodbye World")