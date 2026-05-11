RED = "RED"
GREEN = "GREEN"

signal_state = RED


def is_red_light():
    return signal_state == RED


def set_signal_state(state):
    global signal_state
    signal_state = state


def get_signal_state():
    return signal_state