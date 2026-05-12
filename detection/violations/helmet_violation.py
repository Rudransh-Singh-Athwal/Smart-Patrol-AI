helmet_violation_ids = set()
triple_riding_ids = set()


def check_triple_riding(
    tracker_id,
    rider_count
):

    if tracker_id in triple_riding_ids:
        return False

    if rider_count >= 3:
        triple_riding_ids.add(tracker_id)
        return True

    return False


def check_helmet_violation(
    tracker_id,
    helmet_detected
):

    if tracker_id in helmet_violation_ids:
        return False

    if not helmet_detected:
        helmet_violation_ids.add(tracker_id)
        return True

    return False