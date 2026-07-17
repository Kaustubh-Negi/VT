from ultralytics import YOLO


class Tracker:

    def __init__(self, model):

        self.model = model

    def track(self, frame):

        return self.model.track(

            source=frame,

            persist=True,

            tracker="bytetrack.yaml",

            verbose=False

        )