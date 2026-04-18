import asyncio
import network
from machine import reset, Pin

import dont_commit
import show as lcd

POLL_INTERVAL = .5
BUTTON_PIN = 34

async def main():
    show = lcd.Show()
    button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_DOWN)

    show.line("Connecting...")

    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(dont_commit.secrets['ssid'], dont_commit.secrets['wifi_pw'])

    while not wlan.isconnected():
        await asyncio.sleep(0.5)

    show.line("Connected!")

    while True:
        rssi = wlan.status('rssi')
        ssid = dont_commit.secrets['ssid']
        pressed = "YES" if button.value() else "no"
        show.dict({
            'SSID': ssid,
            'RSSI': f"{rssi} dBm",
            'BTN': pressed,
        })
        await asyncio.sleep(POLL_INTERVAL)

try:
    asyncio.run(main())
except Exception:
    reset()
