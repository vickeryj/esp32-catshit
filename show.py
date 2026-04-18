from ssd1306 import SSD1306_I2C
from machine import I2C, Pin

class WDT_NOP:
    def feed(self):
        return

class DummyOLED:
    def text(self, _, __, ___):
        return

    def fill(self, _):
        return

    def show(self):
        return

    def poweron(self):
        return

    def poweroff(self):
        return

class Show:

    def __init__(self, wdt = WDT_NOP()):
        oled_i2c = I2C(1, sda=Pin(21), scl=Pin(22), freq=200000)
        self.lines = []
        try:
            self.oled = SSD1306_I2C(128, 64, oled_i2c)
        except:
            print('Failed to initialize screen')
            self.oled = DummyOLED()
        self.wdt = wdt

    def _render(self):
        try:
            self.oled.fill(0)
            offset = 0
            for index, line in enumerate(self.lines):
                if index == 1:
                    offset += 6
                self.oled.text(line, 0, offset)
                offset += 12
            self.oled.show()
        except Exception as err:
            print(f'render error: {err}')

    def line(self, text):
        self.wdt.feed()
        print(text)
        if len(self.lines) > 3:
            self.lines = []
        self.lines.append(text)
        self._render()

    def dict(self, dict):
        self.wdt.feed()
        self.lines = [f"{k}: {v}" for k, v in dict.items()]
        for line in self.lines:
            print(line)
        self._render()

    def display_on(self):
        print('Screen on')
        self.oled.poweron()

    def display_off(self):
        print('Screen off')
        self.oled.poweroff()