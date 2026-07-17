import time


class HealthMonitor:

    def __init__(self, camera_manager):

        self.manager = camera_manager

    def check(self):

        for camera in self.manager.cameras.values():

            if not camera.connected:

                print(f"Reconnecting {camera.camera_id}")

                camera.connect()

    def start(self):

        while True:

            self.check()

            time.sleep(5)