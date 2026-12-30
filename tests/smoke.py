"""Isolated test with fake climate and button services. No network or hardware."""

import tempfile
from pathlib import Path
import asyncio, yaml
from homeassistant.core import HomeAssistant
from homeassistant.setup import async_setup_component
from homeassistant.const import EVENT_HOMEASSISTANT_START


async def run():
    tmp = tempfile.TemporaryDirectory()
    h = HomeAssistant(tmp.name)
    h.config.skip_pip = True
    from homeassistant import loader

    loader.async_setup(h)
    cfg = yaml.safe_load(
        (Path(__file__).resolve().parents[1] / "home-assistant/x2d.yaml").read_text()
    )
    from homeassistant import bootstrap, config_entries

    h.config_entries = config_entries.ConfigEntries(h, cfg)
    await bootstrap.async_load_base_functionality(h)
    for c in cfg:
        assert await async_setup_component(h, c, cfg), c
    await h.async_start()
    await h.async_block_till_done()

    def state(e):
        return h.states.get(e).state

    print(
        "INIT",
        state("input_datetime.x2d_inici_dia"),
        state("input_number.x2d_nit"),
        state("input_boolean.x2d_configurat"),
    )
    assert state("input_boolean.x2d_configurat") == "on"
    climate = "climate.x2d_esp32_rx_calefaccio_casa"
    radio = "sensor.x2d_esp32_rx_control_x2d_v11"
    h.states.async_set(climate, "off", {"temperature": 18})
    h.states.async_set("sensor.temperatura_calefaccio", "22")
    h.states.async_set(radio, "Preparat")
    calls = []

    async def fake(call):
        calls.append(call.service)
        if call.service == "set_temperature":
            h.states.async_set(
                climate, state(climate), {"temperature": call.data["temperature"]}
            )
        elif call.service == "set_hvac_mode":
            h.states.async_set(
                climate, call.data["hvac_mode"], dict(h.states.get(climate).attributes)
            )

    for s in ("set_temperature", "set_hvac_mode"):
        h.services.async_register("climate", s, fake)
    h.services.async_register("button", "press", fake)
    for p in ["Dia", "Nit", "Apagat", "Dia", "Manual"]:
        await h.services.async_call(
            "script",
            "x2d_control",
            {"perfil": p, **({"graus": "20.5"} if p == "Dia" else {})},
            blocking=True,
        )
        await h.async_block_till_done()
        print(p, state(climate), state("input_boolean.x2d_horari_actiu"), calls)
        assert state(climate) == ("heat" if p in ["Dia", "Nit"] else "off")
        assert state("input_boolean.x2d_horari_actiu") == (
            "on" if p == "Dia" else "off"
        )
        assert ("press" in calls) == (p == "Manual")
        calls.clear()
    await h.async_stop()
    tmp.cleanup()


asyncio.run(run())
