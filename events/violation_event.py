from dataclasses import dataclass
from datetime import datetime

from .event import Event


@dataclass
class ViolationEvent(Event):

    track_id: int

    violation: str

    severity: str

    camera_id: str

    image_path: str | None

    duration: float