# Instal·lació en un entorn de proves

Comença amb els serveis simulats. Per fer la integració real, comprova el funcionament de l’aturada i el mitjà de control de reserva. No instal·lis aquesta còpia pública damunt d’una instal·lació activa sense revisar noms i credencials.

## 1. Entitats necessàries

El paquet **no crea el termòstat ni el pont**. Adapta les referències de tots els YAML al registre d’entitats local.

| Identificador d’exemple | Contracte |
|---|---|
| `climate.x2d_esp32_rx_calefaccio_casa` | Termòstat amb modes `off` i `heat`, atribut `temperature` i passos de 0,5 °C. |
| `sensor.temperatura_calefaccio` | Mesura ambiental en °C. No facis servir una consigna. |
| `sensor.x2d_esp32_rx_control_x2d_v11` | Estat de la passarel·la. Cal respectar els literals del [contracte](radio.md). |
| `button.x2d_esp32_rx_habilitar_control_x2d` | Habilita la passarel·la quan les comprovacions locals ho permeten. |
| `button.x2d_esp32_rx_aturar_i_bloquejar_x2d` | Demana OFF i bloqueja el pont. |
| `sensor.x2d_esp32_rx_demanda_calefaccio_x2d` i `sensor.x2d_esp32_rx_antiguitat_demanda_x2d` | Última ordre del TYBOX i antiguitat en segons. Només indicatius. |

Al prototip, un ajudant de termòstat genèric en mode calefacció utilitza el sensor ambiental i l’interruptor virtual `switch.x2d_esp32_rx_calefaccio_x2d`. Cal validar els temps de cicle amb l’equip concret.

## 2. Servidor

1. Fes una còpia de seguretat. Configura l’hora local a Home Assistant. El prototip utilitza Europe/Madrid.
2. Copia **només** `home-assistant/x2d.yaml` a `/config/packages/x2d.yaml`. Integra aquesta línia sota el bloc `homeassistant` existent si encara no utilitzes paquets. Conserva qualsevol estructura de paquets que ja tinguis.

   ```yaml
   homeassistant:
     packages: !include_dir_named packages
   ```

3. A Home Assistant OS executa `ha core check`. Amb la calefacció aturada i el relé verificat, reinicia Home Assistant si la comprovació ha passat.
4. Verifica els ajudants `input_datetime.x2d_inici_dia`, `input_datetime.x2d_inici_nit`, `input_number.x2d_dia` i `input_number.x2d_nit`. S’inicialitzen una vegada. Evita posar la mateixa hora d’inici i de final. Deixa que l’script gestioni els dos booleans interns.
5. Afegeix una targeta manual al tauler i enganxa-hi `home-assistant/dashboard.yaml`. Selecciona «Dia» per activar l’horari. La nit fixa suspèn els canvis programats.
6. Si el pont ho requereix, adapta `heartbeat.example.yaml` a l’editor YAML d’una sola automatització. Cal una font de temperatura fiable i l’acció ESPHome correcta. No dupliquis una supervisió existent.

## 3. Pantalla opcional

Copia `esphome/panel.yaml` al Device Builder, amb nom únic. Configura els secrets locals seguint `secrets.yaml.example`. Utilitza una clau d’API de 32 bytes en Base64 i una contrasenya OTA pròpies. Conserva les credencials reals d’un dispositiu existent. Els exemples públics porten marcadors.

Revisa el model ESP32-2432S028, els pins SPI, la calibració tàctil XPT2046 i la zona horària del rellotge. Substitueix `climate.ac_example`, `light.tv_example`, `light.room_example` i `weather.home_example`. L’adreça de la font d’icones ha de ser accessible durant la compilació. Permet al panell de confiança executar accions de Home Assistant des de la integració ESPHome.

La xifra gran és el perfil en edició. «Aplicar horari» desa la temperatura de dia i activa el programa. «Aplicar nit fixa» desa la de nit i suspèn el programa. Per editar la temperatura nocturna sense sortir de l’horari, fes-ho a la targeta del mòbil.

## Proves

- `python tests/schedule.py` comprova els límits de l’horari, la nit fixa i un interval que creua mitjanit.
- Per a la prova d’integració, utilitza un **segon entorn virtual buit** amb Python 3.12. Executa `python -m pip install -r tests/requirements-ha.txt` i `python tests/smoke.py`. La versió fixada de Home Assistant serveix per a la prova aïllada. S’executa amb un directori temporal i serveis simulats. No hi ha cap connexió al teu servidor domèstic.
- ESPHome 2026.4.0 ha generat el codi amb `esphome compile --only-generate esphome/panel.yaml` i secrets de prova. Abans d’instal·lar, compila amb els teus ajustos.

Per retirar el paquet, atura el control digital, comprova el relé i recupera el control físic. Retira la targeta i el paquet, valida la configuració i reinicia. Conserva la configuració dels altres paquets.
