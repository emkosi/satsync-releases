# SatSync • skúšobné vydania

Tu sa overuje distribúcia televíznych piconov pre Enigma2. Vydanie **Daystar TV · test 1** je určené výlučne na kontrolu stiahnutia a podpisu. Automatická inštalácia je vypnutá.

[Skúšobné vydanie Daystar TV](https://github.com/emkosi/satsync-releases/releases/tag/daystar-test-v1) obsahuje picon 220 × 132 px ako samostatný PNG aj ako ZIP s jediným súborom. Vyberaj iba priložené súbory vydania. Automaticky vytvorené archívy zdrojového kódu majú iný obsah.

## Overenie na PC

1. Ulož päť príloh vydania do samostatného priečinka `trial`. ZIP nerozbaľuj.
2. Porovnaj odtlačok verejného kľúča `daystar-test.pem` s hodnotou získanou od vydavateľa nezávislou cestou.
3. Na počítači s Pythonom 3 a OpenSSL 3 spusti už overený skript `python3 -I verify.py trial`. Skontroluje Ed25519 podpis, platnosť, názvy, veľkosti, odtlačky aj zhodu PNG s obsahom ZIP.

Tento jednorazový kľúč patrí len k skúške. Samotné stiahnutie verejného kľúča spolu s dátami nezakladá dôveru. Skúška má platnosť 30 dní od podpisu.

Súbory neobsahujú inštalátor, nastavenia prijímačov ani adresy streamov. Názov a značka Daystar TV patria príslušným vlastníkom.
