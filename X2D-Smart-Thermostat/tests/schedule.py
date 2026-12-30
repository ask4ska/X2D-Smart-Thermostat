"""Render both real templates for each minute. Uses no device or HA credentials."""

from pathlib import Path
import datetime
import jinja2
import yaml

root = Path(__file__).resolve().parents[1] / "home-assistant"
package = yaml.safe_load((root / "x2d.yaml").read_text(encoding="utf-8"))
assert (
    len(yaml.safe_load((root / "dashboard.yaml").read_text(encoding="utf-8"))["cards"])
    == 3
)
steps = package["script"]["x2d_control"]["sequence"]
auto = next(a for a in package["automation"] if a["id"] == "x2d_ha_horari_14")
manual = next(x["variables"]["objectiu"] for x in steps if "variables" in x)
schedule = auto["actions"][0]["variables"]["objectiu"]
assert [i["action"] for i in auto["actions"] if "action" in i] == [
    "climate.set_temperature"
]
for start, end in [(350, 1380), (1320, 360)]:
    values = {
        "input_datetime.x2d_inici_dia": f"{start // 60:02}:{start % 60:02}:00",
        "input_datetime.x2d_inici_nit": f"{end // 60:02}:{end % 60:02}:00",
        "input_number.x2d_dia": "20",
        "input_number.x2d_nit": "17",
    }
    for code, mode in [(manual, "Nit"), (manual, "Dia"), (schedule, "Dia")]:
        template = jinja2.Template(code)
        for minute in range(1440):
            moment = datetime.datetime(2026, 1, 1, minute // 60, minute % 60)
            target = float(
                template.render(states=values.get, now=lambda: moment, perfil=mode)
            )
            day = (minute - start) % 1440 < (end - start) % 1440
            assert target == (20 if mode == "Dia" and day else 17), (
                mode,
                minute,
                target,
            )
print("OK: 8640 schedule checks")
