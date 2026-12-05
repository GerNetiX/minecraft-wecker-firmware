# Minecraft-Wecker · Firmware & Flash-Tool

Öffentliche Downloads für den GerNetiX-Minecraft-Wecker mit Spiele-Sammlung.

**[Im Browser installieren](https://gernetix.github.io/minecraft-wecker-firmware/)** · **[Programme und Firmware herunterladen](https://github.com/GerNetiX/minecraft-wecker-firmware/releases/latest)**

Nur für das **LCDWIKI ES3C28P mit ESP32-S3, 16 MB Flash und 8 MB PSRAM (N16R8)**. Ein beliebiges anderes ESP32-S3-Board ist nicht automatisch kompatibel.

## Der einfache Weg

1. Board mit einem **USB-Datenkabel** am Computer anschließen.
2. Die [Installationsseite](https://gernetix.github.io/minecraft-wecker-firmware/) in **Chrome oder Edge auf Windows oder Mac** öffnen.
3. Boardmodell und Neuinstallation bestätigen, „Firmware installieren“ auswählen und den USB-Anschluss freigeben.
4. Nach dem Neustart auf dem Touchdisplay **WLAN** öffnen, Netz auswählen und Passwort eingeben. Danach synchronisiert sich die Uhrzeit.
5. Unter **Uhr / Wecker** die Weckzeiten einstellen.

**Die Neuinstallation löscht die bisherige Firmware sowie WLAN-Einstellungen und Weckzeiten.** Sie ist bewusst kein Update mit Datenerhalt. Es werden keine WLAN-Zugangsdaten oder Aufnahmen an GitHub gesendet.

## Flash-Programme für Windows und Mac

Die [Release-Downloads](https://github.com/GerNetiX/minecraft-wecker-firmware/releases/latest) enthalten:

| Computer | Download |
| --- | --- |
| Windows 10/11, 64 Bit | `Minecraft-Wecker-Flasher-Windows-x64.zip` |
| Mac mit Apple-Chip | `Minecraft-Wecker-Flasher-macOS-arm64.zip` |
| Mac mit Intel-Prozessor | `Minecraft-Wecker-Flasher-macOS-x64.zip` |

ZIP entpacken und das Programm öffnen. Unter Windows muss der gesamte entpackte Programmordner zusammenbleiben. Firmware auswählen, „USB suchen“ und den passenden Anschluss auswählen, dann „Firmware installieren“. Die mitgelieferten Dateien werden anhand ihrer SHA-256-Prüfsummen kontrolliert. Vor dem Löschen prüft das Programm ESP32-S3 und 16 MB Flash. Es gibt keine automatische Installation und keine Installation auf alle gefundenen Boards.

Die Programme arbeiten **offline**, enthalten ihre Python-Laufzeit und brauchen keine separate Python-/Arduino-/PlatformIO-Installation. Sie sind nicht mit einem kostenpflichtigen Entwicklerzertifikat signiert. Bei einer Systemmeldung unter macOS kann die App nach eigenem Prüfen unter Systemeinstellungen → Datenschutz & Sicherheit freigegeben werden. Alternativ den Browser-Installer benutzen. Für Windows ARM und ältere macOS-Versionen wird kein eigenes natives Paket zugesichert.

## Firmwarestände

| Stand | Status | Inhalt |
| --- | --- | --- |
| **1.0.0 · empfohlen** | Firmware vom 21.10.2026, am Board im bisherigen Projektbetrieb bestätigt | Uhr, drei täglich wiederkehrende Weckzeiten, fünf synthetische Wecktöne, Spiele, Touch-WLAN-Einrichtung, globale Lautstärke, Akku-Spannungsschätzung und Backlight-Abschaltung |
| **Vorschau 26.10.2026** | Kompiliert und hostgetestet, **Boardtest offen** | Zusätzlich lokale Klatschreaktion und vorläufiger Deep-Sleep-Akkuschutz |

Der empfohlene Stand entspricht exakt der bereits bestätigten App-Datei mit SHA-256 `1b3c98b102b33b273c6071da9b11a6f43869c6a6c69f0bbdf6e5fdc096c62629`.

Die Prozentanzeige ist eine grobe Schätzung aus der Akkuspannung, keine genaue Kapazitätsmessung. Das Board meldet der Firmware weder USB-Versorgung noch Ladestrom zuverlässig.

In der **Vorschau** führt eine mindestens eine Minute lang mehrfach bestätigte Spannung von höchstens 3,30 V in Deep Sleep. Alle fünf Minuten wird geprüft, ab 3,50 V startet die Anwendung wieder. **Im Schutzschlaf klingelt kein Alarm.** Die Schwellen sind nicht am konkreten Akku kalibriert; der Akku wird nicht elektrisch getrennt. Das Laden-Problem aus der Entwicklung ist damit nicht als behoben nachgewiesen. Klatschpegel, Gesamtschlafstrom und Wiederanlauf benötigen den physischen Boardtest. **Freie Sprachbefehle, „Hey Nexi“, Sprachdienst und gesprochene Antworten sind auch in der Vorschau nicht aktiv.**

## Einzelne Binaries

Unter [`firmware/stable/`](firmware/stable/) und [`firmware/preview/`](firmware/preview/) liegen:

| Datei | Adresse | Zweck |
| --- | --- | --- |
| `factory.bin` | `0x0` | Komplettes Neuinstallationsimage; überschreibt auch den Bereich der Einstellungen |
| `bootloader.bin` | `0x0` | Bootloader |
| `partitions.bin` | `0x8000` | Partitionstabelle |
| `ota_data_initial.bin` | `0xF000` | Initiale OTA-Auswahl |
| `firmware.bin` | `0x20000` | Anwendung in `ota_0` |

[`firmware/catalog.json`](firmware/catalog.json) enthält Versionen, Größen und SHA-256-Prüfsummen. Das komplette Neuinstallationsimage wurde aus diesen bereits kompilierten Dateien zusammengesetzt; hierfür wurde die Firmware nicht neu kompiliert. Es enthält **keinen Geräte-Flashdump, kein provisioniertes NVS und keine privaten Schlüssel**. Eine einzelne App-Datei ist kein vollständiges Erstinstallationspaket. Bei manuellen Updates ist zusätzlich zu prüfen, welcher OTA-Slot aktiv ist; ein Schreiben nach `0x20000` allein garantiert bei vorhandener OTA-Auswahl nicht den Start dieser App.

## Falls die Verbindung nicht klappt

- Ein USB-Datenkabel verwenden; reine Ladekabel funktionieren nicht.
- Serielle Monitore und andere Flash-Programme schließen.
- Falls nötig **BOOT gedrückt halten, RESET kurz drücken, BOOT loslassen**. Ohne RESET-Taste beim USB-Einstecken BOOT halten. Danach Anschluss neu auswählen.
- Bei mehreren Boards nur das zu installierende anschließen.
- Kein `--force` und keine Abschaltung von Secure-Boot-/Flash-Schutzmechanismen verwenden.

## Für die MakerWorld-Anleitung

Dieser Link bleibt der Einstieg unabhängig von neuen Versionen:

**https://gernetix.github.io/minecraft-wecker-firmware/**

Für direkte Downloads: **https://github.com/GerNetiX/minecraft-wecker-firmware/releases/latest**

Dieses Repository enthält die öffentlichen Firmware-Artefakte und die Quellen des Installers. Die privaten CAD-/Druckdateien im separaten Gehäuse-Repository werden dadurch nicht öffentlich.

## Entwicklung und Nachweise

```sh
python -m venv .venv
# Umgebung entsprechend dem Betriebssystem aktivieren
python -m pip install -r requirements-build.txt
python -m unittest discover -s tests -v
python -m flasher.app --self-test
python -m flasher.app
```

Native Programme werden mit `python tools/build_apps.py` auf dem jeweiligen Betriebssystem gebaut. Der erzeugte Programmbuild führt seinen eigenen Dateiprüfungs-/Import-Selbsttest aus, ohne einen seriellen Anschluss zu öffnen. Browser-Installer: `npm ci --ignore-scripts`, dann `python tools/build_site.py`.

GitHub Actions baut Windows x64, macOS Apple-Chip und macOS Intel getrennt. Die Tests prüfen unter anderem Prüfsummen, Factory-Offsets, leeren NVS-Bereich, ausdrückliche Löschbestätigung und den Abbruch vor dem Schreiben bei falscher Flashgröße. Ein physischer End-to-End-Test der neuen Installer auf Windows und Mac ist damit **nicht** ersetzt. Während der Erstellung dieses Repositories wurde kein Board geflasht.

## Lizenzen und Herkunft

Die **Quellen des Flash-Tools und der Installationsseite** stehen unter GPL-3.0-or-later; siehe [LICENSE](LICENSE). Die Firmwaredateien sind ein separat mitgeliefertes Firmware-Artefakt aus dem GerNetiX-Projekt; die Lizenz des Flash-Tools erklärt die Firmware nicht pauschal zu GPL-Software. Die jeweiligen Rechte und Lizenzbedingungen der eingebundenen Komponenten bleiben bestehen. Siehe [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

Privates Fanprojekt. Nicht mit Mojang oder Microsoft verbunden. Kein offizielles Minecraft-Produkt. Die Wecktöne sind synthetische Eigenkompositionen; es werden keine Original-Spielaufnahmen mitgeliefert.
