# Bestellhinweise (JLCPCB / PCBWay / AISLER)

## Allgemein
- Dateiformat: Gerber RS-274X + Excellon Drill.
- Material Startpunkt: FR4, 1.6 mm, 1 oz, HASL lead-free.
- 2-Lagen ausreichend für alle 4 Boards (Stand jetzt).

## Board-spezifisch
- `ESP_RJ45_Adapter`: kleine Interface-Platine, bevorzugt 2-Lagen.
- `Remote_RJ45_Controller`: 2-Lagen mit durchgehender GND-Fläche empfohlen.
- `IR_Senderleiste`: lange, schmale Platine; ggf. V-Cut/Mouse-bites für Panel.
- `IR_Empfaengerleiste`: lange, schmale Platine; gleiche Mechanik wie Senderleiste.

## Assembly-Daten
Wenn SMD-Bestückung genutzt wird:
1. BOM (CSV) je Board hochladen.
2. Pick&Place (Centroid CSV) je Board hochladen.
3. Rotation/Origin gegen Vorschau prüfen.

## Wichtige Hinweise
- RJ45-Belegung ist proprietär (kein Ethernet/PoE).
- Beim Upload eindeutige Boardnamen verwenden.
- Nach CAM-Vorschau: Layer-Reihenfolge, Bohrungen, Board-Outline kontrollieren.
