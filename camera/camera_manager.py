from .camera_stream import CameraStream


class CameraManager:

    def __init__(self):
        self.cameras = {}

    def add_camera(self, camera_id, source):

        camera = CameraStream(camera_id, source)

        camera.connect()

        self.cameras[camera_id] = camera

    def remove_camera(self, camera_id):

        if camera_id in self.cameras:

            self.cameras[camera_id].disconnect()

            del self.cameras[camera_id]

    def get_frame(self, camera_id):

        if camera_id not in self.cameras:
            return None

        return self.cameras[camera_id].read()

    def get_all_frames(self):

        frames = {}

        for camera_id, camera in self.cameras.items():

            frames[camera_id] = camera.read()

        return frames