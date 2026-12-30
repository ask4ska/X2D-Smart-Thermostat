# Pont X2D del prototip

El receptor de la caldera conserva el cablejat original. Una ESP32 DevKit amb CC1101 fa de pont entre les demandes digitals i el receptor. Una altra ESP32 gestiona la pantalla.

## Connexions de baixa tensió observades

| CC1101 | ESP32 DevKit |
|---|---|
| VCC | 3V3 |
| GND | GND |
| SCK | GPIO18 |
| MISO | GPIO19 |
| MOSI | GPIO23 |
| CSN | GPIO27 |
| GDO0 | GPIO25 |
| GDO2 | GPIO26 |

Comprova la serigrafia i el model abans de connectar res. El muntatge experimental va utilitzar un mòdul anunciat per a 433 MHz en una instal·lació de 868 MHz. No s’ha mesurat la potència radiada ni la qualitat de l’adaptació. Per a un muntatge nou, verifica que tant la placa com l’antena siguin adequades per a la banda i que l’ús compleixi la normativa local.

## Contracte de la passarel·la

L’exemple `bridge.example.yaml` mostra la part ESPHome compartida per la V12 i la V15. Necessita un fitxer local `radio-local.yaml` amb la definició de la placa i el component `cc1101_x2d`. Queden fora el codi font extern, les trames vinculades al receptor i els identificadors de la llar. El projecte original enllaçat al README no és un substitut directe del component adaptat.

El component local ha d’oferir `sample11(float)`, `enable11(bool)`, `request11(bool)`, `test_off(bool)`, `demand11()`, `status11()`, `last10()` i `is_failed()`. Els noms V11 es conserven per compatibilitat amb el registre de Home Assistant.

| Estat | Interpretació |
|---|---|
| `Preparat` | El pont pot acceptar una demanda. |
| `Deshabilitat` | Cal una ordre explícita o una recuperació en repòs autoritzada. |
| `Demanda ON` | El controlador vol calor. No confirma el relé. |
| `Espera 5 min` | Pausa entre arrencades. Cal tornar a aplicar si s’ha rebutjat l’ordre. |
| `Enviant OFF` | Hi ha una seqüència d’aturada en curs. |
| `Sense temperatura valida` | Cal revisar el sensor i el senyal de supervisió. |

## Què queda pendent de verificar

En el prototip V15, el controlador local rebutja temperatures fora de [5, 26) °C, caduca la lectura als 90 segons i es bloqueja després de 120 minuts de demanda contínua (30 minuts en la V12). Són límits experimentals del controlador privat. El paquet de Home Assistant per si sol no els implementa. La supervisió d’exemple comprova l’antiguitat de l’últim informe de l’aire condicionat. Un informe recent tampoc garanteix que el sensor mesuri bé.

La ràdio no aporta confirmació independent del contacte. El TYBOX amb piles pot sobreescriure una ordre digital. Sense piles no pot reprendre el control. «Apagat» atura la demanda digital, però no impedeix que un altre emissor activi el receptor.

Abans d’un ús desatès cal verificar amb un professional el comportament del receptor en perdre el senyal, els talls de corrent i la protecció antigel independent. Una avaria pot impedir que arribi l’ordre d’aturada. No obris el receptor de xarxa ni desconnectis el pont amb la caldera escalfant per simular una fallada.
