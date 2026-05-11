violated_vehicle_ids = set()


def check_wrong_lane_violation(
    tracker_id,
    lane_name
):

    if tracker_id in violated_vehicle_ids:
        return False

    # Example rule:
    # motorcycles should not enter RIGHT lane

    if lane_name == "RIGHT":

        violated_vehicle_ids.add(tracker_id)
        return True

    return False