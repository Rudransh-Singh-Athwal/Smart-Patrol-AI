crossed_vehicle_ids = set()

def check_red_light_violation(
    tracker_id,
    vehicle_center_y,
    stop_line_y,
    is_red
):
    if tracker_id in crossed_vehicle_ids:
        return False

    if is_red and vehicle_center_y > stop_line_y:
        crossed_vehicle_ids.add(tracker_id)
        return True

    return False