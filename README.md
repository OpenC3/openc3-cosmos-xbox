# OpenC3 COSMOS Xbox Plugin

This plugin provides a target and interface to connect to an Xbox Series X|S controller over Bluetooth.
Requires COSMOS 8.0 or later

## Connect the controller

1. Hold the pair button on top of the controller until the Xbox button flashes quickly
1. Pair "Xbox Wireless Controller" in the Bluetooth settings of the computer which runs the bridge

USB isn't supported, because the controller uses Microsoft's own protocol there.

## Upload plugin

1. Go to localhost:2900/tools/admin
1. Click the paperclip icon and choose your plugin.gem file
1. Fill out plugin parameters
1. Click Install

`xbox_serial_num` is the controller's serial number, which discovery fills in. To use the first controller found instead, set
it to `None`.

## Supported Controllers

| Controller | Product ID | Tested with |
| --- | --- | --- |
| Xbox Series X\|S | 0x0B13 | Firmware 5.9.2709.0 on macOS |

Older controllers and the Elite have other product IDs and may send other reports. The plugin hasn't been tested with a bridge on
Linux or Windows.

## Ontologies

The controller implements the standard GAMEPAD ontology, so anything written for GAMEPAD works with it:

| Ontology | Packet or command | Native packet or command |
| --- | --- | --- |
| GAMEPAD | GAMEPAD_STATE | STATE |
| GAMEPAD | GAMEPAD_RUMBLE | SET_RUMBLE |

The Share button is BUTTON_CAPTURE. The controller only reports the position of its triggers, so BUTTON_LEFT_TRIGGER and
BUTTON_RIGHT_TRIGGER are PRESSED above 10%. GAMEPAD_STATE leaves out controls it doesn't have, such as paddles.

There is no BATTERY, because the controller's reports don't contain its battery level.

## Telemetry

| Packet | Source |
| --- | --- |
| STATE | Input report 0x01: sticks, triggers, directional pad and all buttons |

The controller only sends a report when something changes. While it's silent, the interface repeats the last one every second, so
COSMOS doesn't show a connected controller as stale.

## Commands

| Command | Sent as |
| --- | --- |
| SET_RUMBLE | Output report 0x03: strength of the four motors (left, right and one in each trigger), and their timing |

The controller has no command which rumbles forever. By default, SET_RUMBLE asks for the longest time it accepts: 2.55 seconds,
repeated 235 times. GAMEPAD_RUMBLE does the same for the left and right motors, and stops the ones in the triggers.

## Dashboards

The Controller dashboard shows the standard Gamepad panel, graphs of the sticks and triggers, and buttons for the rumble.

## Tests

The tests need Python with the `openc3` and `pytest` packages. They use reports recorded from a real controller.

```bash
python -m pytest test
```
