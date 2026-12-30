# X2D heating with Home Assistant and ESPHome

Two ESP32 boards have separate jobs. One runs the touchscreen. The other interfaces with an existing heating receiver through a CC1101. Home Assistant owns the schedule, so unplugging the screen does not stop scheduled changes.

**Day** follows the daily schedule (05:50–23:00 at 20 °C, otherwise 17 °C). **Fixed night** holds the night target. **Off** cancels digital heating. **Manual** requests shutdown and locks the digital bridge so the original battery-powered thermostat can be used again.

The public files include the Home Assistant package, dashboard, ESPHome display and a bridge interface example. The device-specific transmitter and third-party driver are excluded. The code expects an existing compatible thermostat and bridge. [Setup](setup.md) lists the entity contract. UI labels and state strings are in Catalan.

To run the schedule tests without hardware, install [the test dependencies](../tests/requirements.txt) in a virtual environment and run `python tests/schedule.py` from the repository root.

**Experimental.** The relay does not acknowledge commands to this bridge. The physical thermostat can override commands while powered. Check the actual relay and independent safety controls before relying on any automation. See [radio notes](radio.md).

## Printable bridge enclosure

![Two-piece enclosure rendered from the STL files](enclosure.png)

Print [base](../enclosure/base.stl) and [lid](../enclosure/lid.stl) separately in millimetres. These are cleaned copies of the supplied models for the ESP32 and CC1101 bridge. Both meshes are closed. Physical fit is unverified. Check your board, connectors and antenna clearance before printing. See the [enclosure notes](../enclosure/README.md) for dimensions and original files.

The enclosure adapts [ESP32 + CC1101 case](https://makerworld.com/es/models/2908924-esp32-cc1101-case#profileId-3253062) by ImaRH 3D (@krokus57), listed under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) on MakerWorld. That remix is based on [ESP32 with CC1101 Case](https://www.printables.com/model/1241571-esp32-with-cc1101-case) on Printables. The source model’s CC0 dedication does not license this entire repository.
