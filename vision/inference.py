from .detection import Detection
from .labels import LABELS


class Inference:

    def __init__(self, tracker):

        self.tracker = tracker

    def predict(self, frame):

        detections = []

        results = self.tracker.track(frame)

        for result in results:

            if result.boxes is None:
                continue

            for box in result.boxes:

                track_id = -1

                if box.id is not None:
                    track_id = int(box.id[0])

                cls = int(box.cls[0])

                confidence = float(box.conf[0])

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                detections.append(
                    Detection(
                        track_id=track_id,
                        label=LABELS[cls],
                        confidence=confidence,
                        x1=x1,
                        y1=y1,
                        x2=x2,
                        y2=y2,
                    )
                )

        return detections