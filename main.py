import asyncio
import network
from machine import reset

import dont_commit
import show as lcd

POLL_INTERVAL = 2

async def main():
    show = lcd.Show()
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
        show.dict({
            'SSID': ssid,
            'RSSI': f"{rssi} dBm",
        })
        await asyncio.sleep(POLL_INTERVAL)

try:
    asyncio.run(main())
except:
    reset()
