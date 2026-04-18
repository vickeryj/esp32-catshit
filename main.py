import asyncio
import network
from machine import reset, Pin

import dont_commit
import show as lcd

POLL_INTERVAL = 0.05
BUTTON_PIN = 34
MOTOR_IN1 = 33
MOTOR_IN2 = 32

MOTOR_STATES = ['OFF', 'FWD', 'OFF', 'REV']

def apply_motor(in1, in2, state):
    if state == 'FWD':
        in1.value(1); in2.value(0)
    elif state == 'REV':
        in1.value(0); in2.value(1)
    else:
        in1.value(0); in2.value(0)

async def main():
    show = lcd.Show()
    button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_DOWN)
    in1 = Pin(MOTOR_IN1, Pin.OUT)
    in2 = Pin(MOTOR_IN2, Pin.OUT)

    state_idx = 0
    apply_motor(in1, in2, MOTOR_STATES[state_idx])

    show.line("Connecting...")

    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(dont_commit.secrets['ssid'], dont_commit.secrets['wifi_pw'])

    while not wlan.isconnected():
        await asyncio.sleep(0.5)

    show.line("Connected!")

    btn_count = 0
    DEBOUNCE_COUNT = 5
    while True:
        btn = button.value()
        btn_count = btn_count + 1 if btn else 0
        if btn_count == DEBOUNCE_COUNT:
            state_idx = (state_idx + 1) % len(MOTOR_STATES)
            apply_motor(in1, in2, MOTOR_STATES[state_idx])

        rssi = wlan.status('rssi')
        show.dict({
            'SSID': dont_commit.secrets['ssid'],
            'RSSI': f"{rssi} dBm",
            'MTR': MOTOR_STATES[state_idx],
            'BTN': btn,
        })
        await asyncio.sleep(POLL_INTERVAL)

try:
    asyncio.run(main())
except Exception:
    reset()
