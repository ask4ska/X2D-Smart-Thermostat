# Carcassa del pont ESP32 + CC1101

![Base i tapa vistes des de dalt](../docs/enclosure.png)

La base allotja l’electrònica del pont de ràdio. La tapa incorpora una reixeta i una obertura ovalada. La pantalla tàctil és un dispositiu separat.

| Peça | X × Y × Z en mm | Fitxer d’origen |
|---|---|---|
| [Base](base.stl) | 60 × 55,6 × 36 | [part1](original/esp32+c1101%20part1.STL) |
| [Tapa](lid.stl) | 58 × 51,6 × 1,8 | [part2](original/esp32+c1101%20part2.STL) |

## Abans d’imprimir

1. Obre una còpia de cada peça al laminador, en mil·límetres i al 100 %. Els STL no especifiquen unitats. Compara les mides amb la teva placa.
2. Deixa la base amb la cavitat cap amunt i la tapa plana. Revisa els voladissos, les pestanyes i les ranures a la previsualització per capes.
3. Prova l’encaix amb l’electrònica desconnectada. Comprova l’accés a l’USB, la sortida de l’antena i l’espai del cablejat abans de tancar. Reserva aquesta caixa per a l’electrònica de baixa tensió del pont.

## Preparació dels fitxers

La carpeta [original](original/) conserva els dos STL rebuts. S’han fusionat els quatre cossos de la base amb una unió booleana i s’han unificat els vèrtexs coincidents de la tapa. Les còpies s’han traslladat a l’origen, amb la cara inferior a Z = 0. La tapa original començava a Z = 62.

En tornar a obrir els fitxers exportats, cada peça té un únic volum tancat amb orientació coherent. Les dimensions exteriors es conserven a 0,01 mm. L’encaix, les toleràncies i la resistència de les pestanyes queden pendents de verificació física. Els colors de la imatge són il·lustratius.

## Origen del disseny

La carcassa del pont X2D adapta el model [ESP32 + CC1101 case](https://makerworld.com/es/models/2908924-esp32-cc1101-case#profileId-3253062) d’ImaRH 3D (@krokus57), publicat a MakerWorld sota [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). ImaRH 3D va partir de [ESP32 with CC1101 Case](https://www.printables.com/model/1241571-esp32-with-cc1101-case) de Printables. La dedicació CC0 indicada a MakerWorld correspon al model de partida i no estableix una llicència per al conjunt del repositori.

La carpeta original conté la versió adaptada per al pont abans de la reparació de les malles. El model de MakerWorld es pot consultar a l’enllaç anterior.
