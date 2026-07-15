# Page Turner Remote
 
A small DIY remote that turns pages on your phone. It plugs in as a standard
keyboard and sends the keystrokes that reading apps use to move between
pages, so it works with almost any e-reader or document app — no special app
required.
 
Built around a Raspberry Pi Pico W running MicroPython, with two buttons for
next / previous page.
 
---
 
## What you get
 
- A working page-turner you can build and use in an afternoon.
- The firmware (`main.py`), the circuit for [Wokwi](https://wokwi.com)
  (`diagram.json`), and an image of the wiring (`circuit.png`).
- A clear bill of materials and wiring guide.
---
 
## How it works
 
The Pico connects to the phone with a USB-C OTG cable and is recognized as a
regular USB keyboard — no pairing or setup on the phone. Pressing a button
sends a key (by default the arrow keys), and the reading app turns the page.
The keys are easy to change if your app uses different ones.
 
---
 
## Compatibility
 
So far it has only been tested with a single **Android phone**, where it
works well. Because it behaves as a standard USB keyboard, it should also
work on **other Android phones and tablets** that support USB OTG — though
this hasn't been verified yet. iPhone/iPad and laptops are untested.
 
---
 
## Bill of materials
 
| Item | Notes |
|------|-------|
| Raspberry Pi Pico W | The microcontroller board |
| 2x push buttons | Next / previous page |
| USB-C OTG adapter/cable | Connects the Pico to the phone |
 
---
 
## Wiring
 
```
Button A (next)  : GP14 -> button -> GND
Button B (prev)  : GP15 -> button -> GND
```
 
Internal pull-ups are used, so no external resistors are required. On a
4-pin tactile switch, use two legs on the diagonal, and straddle the
breadboard's center channel. See `circuit.png` for the full diagram.
 
---
 
## Getting started
 
1. Flash the latest MicroPython for the Pico W (must include USB device
   support): <https://micropython.org/download/RPI_PICO_W/>
2. In Thonny, open **Tools → Manage packages**, search for
   `usb-device-keyboard`, and install it to the board.
3. Copy `main.py` to the Pico.
4. Test on a computer first: open a text editor and press the buttons — the
   cursor should move left / right.
5. Connect the Pico to the phone with a USB-C OTG adapter. It is detected as
   a keyboard automatically.
If your reading app uses different keys, change `KEY_NEXT` / `KEY_PREV` at
the top of `main.py` (e.g. to Page Down / Page Up or Space).
 
---
 
## License
 
MIT — see `LICENSE`.
 