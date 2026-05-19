from pathlib import Path
import re, sys

sch = Path('hardware/Remote_RJ45_Controller/Remote_RJ45_Controller.kicad_sch')
if not sch.exists():
    print('FAIL: schematic file missing')
    sys.exit(1)
text = sch.read_text(encoding='utf-8', errors='ignore')

required_tokens = [
    'RJ45 8P8C THT', 'PCA9615', 'MCP23017', 'TLC555', '74HC08', 'ULN2803A', 'JST-XH',
    'SCL+', 'SCL-', 'SDA+', 'SDA-', '+5V', '+3V3', 'GND', 'IR_38K'
]

missing = [t for t in required_tokens if t not in text]

rx_ok = all(f'RX{i}' in text for i in range(1,9))
le_ok = all(f'LED{i}_EN' in text for i in range(1,9))
drv_ok = all(f'LED{i}_DRV' in text for i in range(1,9))

if missing or not rx_ok or not le_ok or not drv_ok:
    print('FAIL: schematic content incomplete')
    if missing:
        print('Missing tokens:', ', '.join(missing))
    if not rx_ok:
        print('Missing RX1..RX8 labels')
    if not le_ok:
        print('Missing LED1_EN..LED8_EN labels')
    if not drv_ok:
        print('Missing LED1_DRV..LED8_DRV labels')
    sys.exit(2)

print('OK: remote schematic contains all required design tokens and labels')
