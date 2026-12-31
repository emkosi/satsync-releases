# SatSync pre Enigma2

Tu nájdeš podpísané vydania doplnku SatSync pre VTi a televízne logá pre Skylink SK a CZ. Každý typ vydania má vlastné číslovanie a samostatný podpisový kľúč.

| Čo potrebuješ | Stabilné vydanie k 31. 12. 2026 | Čo stiahnuť |
|---|---|---|
| Doplnok | [SatSync 0.2.4](https://github.com/emkosi/satsync-releases/releases/tag/plugin-v0.2.4) | Úplný IPK, jeho súbor `.sha256`, `plugin.json` a `plugin.sig` |
| Picony | [picons-v1](https://github.com/emkosi/satsync-releases/releases/tag/picons-v1) | `picons.zip`, `manifest.json`, `manifest.sig` a `satsync-01.pem` |

Použi prílohy konkrétneho vydania v časti **Assets**. Automaticky vytvorené archívy **Source code** neobsahujú inštalačný balík ani sadu piconov.

## Aktualizácia doplnku

Verzia 0.2.4 podporuje prechod z 0.2.3 na Vu+ UNO 4K SE, ZERO a SOLO² s VTi. Verzia 0.2.3 pri dennej kontrole oznámi dostupnosť. Inštalácia 0.2.4 sa vykonáva cez PC po overení podpisu a zálohy. Pri nahrávaní ju odlož. Reštart Enigma2 môže prerušiť obraz aj streamy.

## Overenie na PC

1. Over pôvod verejného kľúča nezávislou cestou. Kľúč priložený k piconom neoprávňuje inštaláciu programu.
2. Pre program over podpis Ed25519 súboru `plugin.json` pomocou `plugin.sig` a dôveryhodného kľúča programu. Skontroluj model, východiskovú verziu, názov, veľkosť a SHA-256 IPK podľa podpísaného súboru.
3. Pri piconoch over `manifest.sig` nad `manifest.json` kľúčom piconov. Pred rozbalením skontroluj odtlačok archívu. Bez overeného podpisu balík nepouži.

[Poznámky k vydaniam](NOTES.md) obsahujú zmeny, kontrolný súčet programu a informácie o pôvodnom teste Daystar TV.
