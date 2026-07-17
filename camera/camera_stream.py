import cv2


class CameraStream:
    def __init__(self, camera_id, source):
        self.camera_id = camera_id
        self.source = source

        self.cap = None
        self.connected = False

    def connect(self):
        self.cap = cv2.VideoCapture(self.source)

        if self.cap.isOpened():
            self.connected = True
            print(f"{self.camera_id} connected")

        else:
            self.connected = False
            print(f"{self.camera_id} failed")

    def read(self):

        if not self.connected:
            return None

        ret, frame = self.cap.read()

        if not ret:
            return None

        return frame

    def disconnect(self):

        if self.cap:
            self.cap.release()

        self.connected = False