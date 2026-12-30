# X2D · Home Assistant + ESP32

**Com vaig integrar la calefacció del saló sense tocar el cablejat de la caldera.**

Ja controlava els llums i l’aire condicionat des d’una pantalla ESP32. Per afegir-hi la calefacció vaig aprofitar el receptor X2D que ja tenia a casa. Un segon ESP32 amb un CC1101 envia les ordres per ràdio. Ara també té una carcassa de dues peces per imprimir en 3D.

[English overview](docs/english.md) · [Instal·lació](docs/setup.md) · [Carcassa 3D](enclosure/) · [Ràdio i límits](docs/radio.md)

![Render dels dos STL del pont de ràdio, amb la base oberta i la tapa ventilada](docs/enclosure.png)

**Impressió 3D** · [Base STL](enclosure/base.stl) · [Tapa STL](enclosure/lid.stl) · [Mides i comprovacions](enclosure/README.md)

La base fa 60 × 55,6 × 36 mm. El render mostra la geometria dels models. Cal comprovar l’encaix amb la placa de cada muntatge.

## Control des del saló

<img src="docs/panel.jpg" width="360" alt="Panell tàctil del prototip amb temperatura ambient de 23,2 graus i perfil Dia a 20 graus.">

*Prototip físic anterior a la V14. El botó «Habilitar» de la foto es va integrar després a l’acció d’aplicar el perfil.*

## Què fa cada peça?

- **Home Assistant** guarda l’horari i les temperatures, calcula la consigna i executa el termòstat.
- **El mòbil i el panell tàctil ESP32** comparteixen els controls. L’horari continua al servidor amb el panell apagat.
- **Una segona ESP32 amb CC1101** connecta el prototip al receptor X2D. La demanda de calor i la posició real del relé són dues dades diferents.

| Selecció | Comportament inicial |
|---|---|
| Dia | 20 °C des de les 05:50 fins abans de les 23:00. La resta del dia, 17 °C. |
| Nit fixa | 17 °C fins al pròxim canvi de mode. |
| Apagat | Cancel·la l’horari i apaga el termòstat virtual. |
| Manual | Sol·licita l’aturada i el bloqueig del pont digital. Cal comprovar que el TYBOX té piles i governa el receptor. |

Els valors es poden editar a Home Assistant. Amb l’horari actiu, el servidor torna a aplicar la consigna programada si detecta un canvi extern. Per ajustar-la, edita el perfil.

## Prova-ho sense maquinari

Des de l’arrel del repositori, amb Python 3.12 i un entorn virtual activat:

```sh
python -m pip install -r tests/requirements.txt
python tests/schedule.py
```

La prova executa les plantilles reals del paquet, minut a minut, amb dos horaris. Resultat esperat: `OK: 8640 schedule checks`. Per provar els quatre modes amb serveis simulats, consulta [les proves d’integració](docs/setup.md#proves).

## Què inclou aquesta versió pública?

| Fitxer | Ús |
|---|---|
| [x2d.yaml](home-assistant/x2d.yaml) | Paquet de Home Assistant amb ajudants, script i automatitzacions. |
| [dashboard.yaml](home-assistant/dashboard.yaml) | Targeta de control amb quatre modes. |
| [panel.yaml](esphome/panel.yaml) | Pantalla LVGL V14 de 320 × 240, llums, climatització i salvapantalles meteorològic. |
| [bridge.example.yaml](esphome/bridge.example.yaml) | Lògica de supervisió i recuperació del pont, amb una dependència local externa. |
| [heartbeat.example.yaml](home-assistant/heartbeat.example.yaml) | Exemple de supervisió de temperatura cada 30 segons. |

**Abast.** El paquet requereix un termòstat i un pont compatibles. El controlador de ràdio, les trames de la instal·lació i les credencials queden fora del repositori. L’exemple del pont no es pot compilar tot sol. Pots executar les proves sense aquesta dependència.

**Estat.** En el prototip es van observar l’encesa i l’apagada físiques. S’han comprovat el paquet públic, les transicions simulades i la generació de C++ del panell. Queden pendents la prova conjunta del panell V14 i el pont V15 i la verificació de l’estat del relé davant una pèrdua de comunicació.

> Prototip experimental. Una ordre enviada no confirma que la caldera s’hagi aturat. Mantén les proteccions independents i el control original disponibles. [Llegeix els límits abans de connectar cap equip](docs/radio.md).

## Crèdits

La carcassa del pont X2D adapta el model [ESP32 + CC1101 case](https://makerworld.com/es/models/2908924-esp32-cc1101-case#profileId-3253062) d’ImaRH 3D (@krokus57), publicat a MakerWorld sota [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). ImaRH 3D va partir de [ESP32 with CC1101 Case](https://www.printables.com/model/1241571-esp32-with-cc1101-case) de Printables. La dedicació CC0 indicada a MakerWorld correspon al model de partida i no estableix una llicència per al conjunt del repositori.

El treball de ràdio parteix de [diorcety/X2D](https://github.com/diorcety/X2D/tree/4d724089425481c50c14115fbbded076c1a848e2). El projecte també fa servir [ESPHome](https://esphome.io/), [Home Assistant](https://www.home-assistant.io/), [LVGL](https://lvgl.io/) i [RadioLib](https://github.com/jgromes/RadioLib). La pantalla descarrega la font [Material Design Icons](https://github.com/Templarian/MaterialDesign-Webfont) per al temps. Projecte independent, sense afiliació amb Delta Dore.
