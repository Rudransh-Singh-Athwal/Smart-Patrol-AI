from supervision import ByteTrack

tracker = ByteTrack()

def update_tracks(detections):
    tracked_objects = tracker.update_with_detections(detections)
    return tracked_objects