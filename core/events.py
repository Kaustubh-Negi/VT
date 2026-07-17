from enum import Enum


class Event(Enum):

    FRAME_CAPTURED = "frame_captured"

    DETECTIONS_READY = "detections_ready"

    VIOLATION_STARTED = "violation_started"

    VIOLATION_UPDATED = "violation_updated"

    VIOLATION_ENDED = "violation_ended"

    INCIDENT_CREATED = "incident_created"

    STORE_EVENT = "store_event"

    CLOUD_UPLOAD = "cloud_upload"

    CAMERA_CONNECTED = "camera_connected"

    CAMERA_DISCONNECTED = "camera_disconnected"