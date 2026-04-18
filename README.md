# esp32-catshit

An ESP32 MicroPython project that connects to WiFi and displays the SSID and signal strength (RSSI) on an SSD1306 OLED screen.

## Hardware

- ESP32 dev board
- SSD1306 OLED display (128x64, I2C)
  - SDA → GPIO 21
  - SCL → GPIO 22
- Momentary push button
  - One leg → GPIO 34 (same side as VN pin)
  - Other leg → 3.3V (use 3.3V, **not** 5V — ESP32 GPIO pins are not 5V tolerant)

## Prerequisites

- [MicroPython](https://micropython.org/download/ESP32_GENERIC/) flashed onto the ESP32
- [`mpremote`](https://docs.micropython.org/en/latest/reference/mpremote.html) installed on your machine:
  ```
  pip install mpremote
  ```

## Setup

1. Create a `dont_commit.py` file with your WiFi credentials (this file is gitignored):

   ```python
   secrets = {
       'ssid': 'your-network-name',
       'wifi_pw': 'your-password',
   }
   ```

2. Find your ESP32's serial port:
   ```
   ls /dev/cu.usbserial-*
   ```

3. Copy all files to the device:
   ```
   mpremote connect /dev/cu.usbserial-0001 \
     cp main.py :main.py + \
     cp show.py :show.py + \
     cp ssd1306.py :ssd1306.py + \
     cp dont_commit.py :dont_commit.py
   ```

4. Reset the device — `main.py` runs automatically on boot:
   ```
   mpremote connect /dev/cu.usbserial-0001 reset
   ```

## What it does

On boot the display shows `Connecting...`, then `Connected!` once WiFi is up. After that it polls every 0.5 seconds and displays the connected SSID, RSSI (signal strength in dBm), and current button state (BTN: YES/no). If the program crashes it automatically resets and reconnects.

## Monitoring serial output

```
mpremote connect /dev/cu.usbserial-0001
```

Press Ctrl+C then Ctrl+D to interrupt and soft-reset the device from the REPL.
