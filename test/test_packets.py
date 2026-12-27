# Copyright 2026 OpenC3, Inc.
# All Rights Reserved.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
# See LICENSE.md for more details.

# This file may also be used under the terms of a commercial license
# if purchased from OpenC3, Inc.

from pathlib import Path

import pytest
from openc3.packets.packet_config import PacketConfig
from recorded_reports import RECORDED, RELEASED

ROOT = Path(__file__).resolve().parent.parent
BUTTONS = [name for name in RECORDED if str(name).startswith("BUTTON_")]
DIRECTIONS = [name for name in RECORDED if isinstance(name, str) and name not in BUTTONS]
AXES = [name for name in RECORDED if isinstance(name, tuple)]


@pytest.fixture(scope="module")
def config():
    config = PacketConfig()
    config.process_file(str(ROOT / "targets/XBOX/cmd_tlm/tlm.txt"), "XBOX")
    config.process_file(str(ROOT / "targets/XBOX/cmd_tlm/cmd.txt"), "XBOX")
    return config


@pytest.fixture
def state(config):
    packet = config.telemetry["XBOX"]["STATE"].clone()

    def read(report):
        packet.buffer = bytes.fromhex(report)
        return {item.name: packet.read(item.name) for item in packet.sorted_items}

    return read


def test_state_has_the_size_of_the_report(config):
    assert config.telemetry["XBOX"]["STATE"].defined_length == 17


def test_nothing_is_pressed_when_released(state):
    values = state(RELEASED)
    assert {values[name] for name in BUTTONS} == {"RELEASED"}
    assert values["DIRECTION"] == "NONE"
    assert values["TRIGGER_LEFT"] == values["TRIGGER_RIGHT"] == 0


@pytest.mark.parametrize("button", BUTTONS)
def test_reports_only_the_pressed_button(state, button):
    values = state(RECORDED[button])
    assert [name for name in BUTTONS if values[name] == "PRESSED"] == [button]
    assert values["DIRECTION"] == "NONE"


@pytest.mark.parametrize("direction", DIRECTIONS)
def test_reports_the_direction(state, direction):
    values = state(RECORDED[direction])
    assert values["DIRECTION"] == direction
    assert not [name for name in BUTTONS if values[name] == "PRESSED"]


@pytest.mark.parametrize("axis", AXES)
def test_reports_the_ends_of_every_axis(state, axis):
    name, value = axis
    assert state(RECORDED[axis])[name] == value


@pytest.mark.parametrize("report", [RELEASED, *RECORDED.values()])
def test_unused_bits_are_zero(state, report):
    values = state(report)
    assert {value for name, value in values.items() if name.startswith("RESERVED")} == {0}


def test_rumble_defaults_to_stopped_for_the_longest_time(config):
    command = config.commands["XBOX"]["SET_RUMBLE"].clone()
    command.restore_defaults()
    assert command.buffer.hex() == "030f00000000ff00eb"


def test_rumble_puts_every_motor_in_its_byte(config):
    command = config.commands["XBOX"]["SET_RUMBLE"].clone()
    command.restore_defaults()
    for number, motor in enumerate(["LEFT_TRIGGER", "RIGHT_TRIGGER", "LEFT", "RIGHT"], start=1):
        command.write(motor, number)
    assert command.buffer.hex() == "030f01020304ff00eb"
