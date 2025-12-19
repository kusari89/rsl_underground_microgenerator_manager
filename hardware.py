from serial import Serial
from serial.threaded import ReaderThread, Protocol
from pyrb.rb.rb_device import RbDevice
from enum import Enum
import time
import serial.tools.list_ports
import threading


class SerialReader(Protocol):
    def connection_made(self, transport):
        print("Connected, ready to receive data...")

    def data_received(self, data):
        rb.process_raw_data(data)

    def connection_lost(self, exc):
        print("Connection lost... Error: " + str(exc))


def open_port(number_port):
    try:
        serial_port = Serial(number_port, 4800)
    except serial.serialutil.SerialException as exs:
        raise exs
    else:
        serial_worker = ReaderThread(serial_port, SerialReader)
        serial_worker.name = 'Thread COM'
        serial_worker.start()
        serial_worker_name = serial_worker.name
        print(f'{serial_worker_name} запущен...')
        rb.send_raw_data_callback = serial_port.write
        return serial_worker


def send_message(cmd, data=None):
    pass


def close_port(serial_worker):
    serial_worker.close()

rb = RbDevice()

StatusCMD = {
    'ping': False,
    'test_alarm': False,
    'get_test_alarm': False,
    'power_enable': False,
    'get_power_enable': False,
    'set_transceiver': False,
    'get_transceiver_value': False,
    'set_attenuator': False,
    'get_attenuator_value': False,
    'low_power_notify': False,
    'get_battery_value': False,
    'set_continue_mode': False,
    'get_continue_mode': False,
    'set_rsl_param': False,
    'get_rsl_param': False,
            }


class CMD(Enum):
    pass

class RslParam(Enum):
    pass


class ExtTest(Enum):
    pass


class Status(Enum):
    pass

