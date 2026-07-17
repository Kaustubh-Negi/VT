from .tracker import Tracker
from .inference import Inference
from .model_loader import ModelLoader


class Detector:

    def __init__(self, model_path):

        loader = ModelLoader(model_path)

        model = loader.get_model()

        tracker = Tracker(model)

        self.inference = Inference(tracker)

    def detect(self, frame):

        return self.inference.predict(frame)