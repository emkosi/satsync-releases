# Poznámky k vydaniam

## [Doplnok 0.2.4](https://github.com/emkosi/satsync-releases/releases/tag/plugin-v0.2.4) · 31. 12. 2026

Model prijímača a jeho úloha sa nastavujú samostatne. Modrým tlačidlom otvoríš nastavenia.

| Úloha | Správanie |
|---|---|
| Satelitný prijímač | Sleduje miestne zoznamy Skylink SK a CZ. Môže poskytovať stream cez OpenWebif. |
| IPTV klient | Vynecháva sledovanie miestneho FastScanu. |
| Kombinovaný | Používa IPTV a sleduje aj dostupné miestne zoznamy SK a CZ. |

Staršie voľby **Samostatný** a **Zdroj streamu** sa načítajú ako **Satelitný prijímač**. Zachová sa voľba automatickej inštalácie piconov. Zmena úlohy nepreladí stanice ani nezmení adresy streamov.

- Súbor `enigma2-plugin-extensions-satsync_0.2.4_all.ipk` má 232 010 bajtov.
- SHA-256 je `a237f4a4449ba272f1800bc035a6ed97de0cd412c9caf3df766d89851bc17219`.
- [Postup overenia podpisu](README.md#overenie-na-pc)

## [Picony v1](https://github.com/emkosi/satsync-releases/releases/tag/picons-v1)

Prvá úplná sada obsahuje 161 priehľadných obrázkov PNG s rozmermi 220 × 132 px. Názvy vychádzajú z úplných referencií služieb. Súčasťou sady nie sú zoznamy staníc ani nastavenia tunerov.

## [Daystar TV · test 1](https://github.com/emkosi/satsync-releases/releases/tag/daystar-test-v1)

Historická skúška overenia jedného obrázka na PC. Testovací kľúč a skript `verify.py` patria len tejto skúške. Platnosť testovacích údajov je 30 dní od podpisu. Balík neinštaluj na prijímač.
