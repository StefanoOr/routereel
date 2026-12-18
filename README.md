# RouteReel 🗺️✈️

Crea **video animati dei tuoi viaggi su mappa**, in stile reel: l'aereo, il treno o l'auto percorrono le tratte, con foto alle tappe, riepilogo finale ed export in **MP4** fino a 4K.

Tutto sta in **un solo file HTML** (`index.html`): nessuna installazione, nessun server.

## Come si usa
1. Apri **https://stefanoor.github.io/routereel/** oppure scarica `index.html` e aprilo con **Chrome** o **Edge** (serve internet per mappa, ricerca luoghi e percorsi).
2. Scegli un viaggio dal menu **I miei viaggi** oppure creane uno nuovo.
3. Aggiungi le tappe (ricerca, coordinate o clic sulla mappa) e il mezzo per ogni tratta.
4. Premi ▶ per l'anteprima, poi **Esporta video**.

## Sul telefono
Apri **https://stefanoor.github.io/routereel/** e installala come app:
- **Android (Chrome)**: pulsante **Installa app** in alto, oppure menu ⋮ → *Installa app*.
- **iPhone (Safari)**: tasto Condividi ⬆︎ → *Aggiungi alla schermata Home*.

L'app si apre anche offline; mappa, ricerca luoghi e percorsi richiedono internet. L'export video funziona con Chrome su Android e con Safari aggiornato su iPhone (consigliato 1080p).

## Funzioni principali
- 8 mezzi con **modelli 3D** (aereo, auto, moto, bus, treno, nave, bici, a piedi) o icone piatte
- Percorsi stradali reali (OSRM), voli su arco o rotta di cerchio massimo, **scali**
- Import tracce **GPX / KML / GeoJSON**
- 6 stili di mappa, **vista globo**, **rilievi 3D**, 6 **stili pronti**
- Camera *Segue*, *Inseguimento 3D* o *Inquadra*, inclinazione 3D
- Foto per tappa (singole o a **mosaico**), **una frase per tappa**, date, contatore km, riepilogo con km e tratte per mezzo
- **Codici aeroporto** sui voli (es. CAG → LIN), rilevati in automatico o scelti a mano
- **Link condivisibile**: un indirizzo che apre il viaggio su un altro PC (senza foto)
- Effetti: scia luminosa, scie dell'aereo, coriandoli all'arrivo
- Durata automatica (più tratte = ritmo più veloce) o fissa 15/30/60 s
- Export MP4 (WebCodecs) 720p–4K, 30/60 fps, con musica; copertina PNG
- Più viaggi salvati nel browser, annulla/ripeti, salvataggio progetto su file

## Pronto per Instagram
- **Zone sicure dei Reel**: titoli, etichette e riepilogo restano fuori da didascalia e pulsanti (in anteprima puoi vedere le zone coperte)
- **Statistiche stile Wrapped**: km con contatore animato, mezzi usati, tratta più lunga, città più visitata
- **Domanda finale** per invitare a commentare (es. "Dove vado nel 2027? ✈️")
- **Sfumatura Instagram** sul percorso e stile pronto **Insta**
- Export 1080×1920 H.264, l'audio AAC (Chrome/Edge su Windows e Mac) è quello accettato da Instagram

## Sviluppo
Il sorgente è `src/app.html`; le librerie vengono incluse nel file finale da `build.py`.

```bash
npm install
python3 build.py   # rigenera index.html
```

## Crediti
Mappe © [OpenStreetMap](https://www.openstreetmap.org/copyright), [CARTO](https://carto.com/attributions), [OpenFreeMap](https://openfreemap.org), Esri.
Ricerca luoghi: Nominatim. Aeroporti: OurAirports (pubblico dominio). Percorsi: OSRM / FOSSGIS.
Librerie: MapLibre GL (BSD-3), three.js (MIT), mp4-muxer (MIT), Lucide (ISC).
