# First power-on checklist

Board / revision:            Serial:            Date:

## Before power
- [ ] Visual check under magnification: bridges, missing parts, diode and capacitor polarity
- [ ] Regulator part numbers on the board match the BOM
- [ ] Resistance from every rail to ground measured and written in `rails.csv`

## First power
- [ ] Bench supply with a current limit, not the real battery or adapter
- [ ] One rail at a time where the design allows it
- [ ] Every rail measured and checked with `rail_check.py`
- [ ] Hot parts checked in the first 30 seconds (thermal camera or careful touch, low voltage only)
- [ ] Idle current written down:            mA

## Then
- [ ] Clock running, reset line correct, debugger connects
- [ ] LED blinks
- [ ] Interfaces tested one by one: UART, I2C, SPI, CAN, Ethernet, RF
- [ ] Every fix logged in `BRINGUP_LOG.md`

> This checklist is for low-voltage boards. Mains boards need isolation, protection and
> someone qualified. Never touch-test one.
