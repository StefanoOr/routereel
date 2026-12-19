<h1 align="center">🗺️✈️ RouteReel</h1>

<p align="center"><b>Trasforma i tuoi viaggi in un video animato su mappa, pronto per Instagram.</b><br>
Scrivi le città, scegli aereo, treno o auto, premi un pulsante: l’app crea il video da sola.</p>

<p align="center">
  <a href="https://stefanoor.github.io/routereel/"><b>👉 Provala subito (gratis, senza registrazione)</b></a>
</p>

<p align="center"><img src="docs/demo.gif" width="300" alt="Esempio di video creato con RouteReel: un aereo vola da Cagliari a Reggio Calabria, Roma e Bari, e alla fine compare il riepilogo con i km percorsi"></p>

---

## Cos’è, in parole semplici
Hai presente quei video in cui un aereo vola sulla mappa da una città all’altra e alla fine compaiono i chilometri percorsi?
**RouteReel li crea per te.** Non serve saper montare video né installare programmi: funziona nel browser, sul computer o sul telefono.

## Come funziona in 3 passi
1. **Scrivi le tappe** del viaggio (es. *Cagliari → Roma → Bari*) e per ogni tratta scegli il mezzo: ✈️ aereo, 🚆 treno, 🚗 auto, 🏍️ moto, 🚌 bus, ⛴️ nave, 🚲 bici o 🚶 a piedi.
2. **Scegli lo stile**: colori, tipo di mappa, foto delle tappe, musica. Ci sono stili già pronti, basta un clic.
3. **Premi “Esporta video”**: dopo qualche minuto hai un file MP4 da pubblicare dove vuoi.

<p align="center"><img src="docs/editor.jpg" width="900" alt="La schermata dell'app: a sinistra l'elenco delle tappe con il mezzo scelto per ogni tratta, a destra l'anteprima del video con l'aereo in volo"></p>

## Pensata per Instagram e TikTok
Formato verticale 9:16, testi lontani dai pulsanti di Instagram, statistiche animate in stile *Wrapped* e una domanda finale per invitare a commentare.

<p align="center"><img src="docs/instagram.png" width="900" alt="Cinque fotogrammi di un video: il percorso sulla mappa, le schede con i km percorsi, i mezzi usati, la tratta più lunga e il riepilogo finale con la domanda Dove vado nel 2027?"></p>

## Anche sul telefono
Apri il sito dal telefono e installala come un’app:
- **Android (Chrome)**: pulsante **Installa app**, oppure menu ⋮ → *Installa app*
- **iPhone (Safari)**: tasto Condividi ⬆︎ → *Aggiungi alla schermata Home*

<p align="center"><img src="docs/mobile.jpg" width="260" alt="RouteReel sul telefono: anteprima del video in alto, tappe del viaggio sotto e schede Percorso, Stile e Video in basso"></p>

## Cosa puoi fare
- 🛩️ **Mezzi in 3D** che si muovono sulla mappa: l’aereo si alza in volo e lascia le scie, l’auto segue le strade vere
- 📸 **Foto alle tappe**, anche più foto insieme a mosaico, e **una frase** per ogni posto
- 🔁 **Scali** (es. Cagliari ✈️ Milano 🚆 Mendrisio) e **codici degli aeroporti** (CAG → LIN)
- 🇮🇹 **Bandiere** accanto alle città e conteggio dei **Paesi visitati**
- 🏛️ **Monumenti 3D** che spuntano alle tappe: Colosseo a Roma, Duomo a Milano, montagne in Svizzera, fari sulle città di mare…
- 🖼️ **Foto di copertina** sfocata dietro il titolo iniziale
- 🌍 Mappe a colori, chiare, scure, **satellite**, con **montagne in 3D** o con la **Terra curva**
- 🎬 Camera che **segue il mezzo** o **lo insegue in 3D**, durata automatica o fissa (15, 30, 60 secondi)
- 🎵 **Musica** di sottofondo che sfuma alla fine
- 📊 Riepilogo con km, giorni, città visitate, voli e treni
- 🔗 **Link da condividere**: chi lo apre vede il tuo viaggio
- 💾 Più viaggi salvati, annulla/ripeti, file del progetto da riaprire
- 📼 Video MP4 fino a **4K**, 30 o 60 fotogrammi al secondo, più una **copertina** PNG

## Domande frequenti
**Costa qualcosa?** No, è gratuita.
**Devo registrarmi?** No. I tuoi viaggi restano salvati nel tuo browser.
**Serve internet?** Sì, per vedere la mappa e cercare le città. L’app però si apre anche offline.
**Quale browser?** Chrome o Edge sul computer; Chrome su Android; Safari aggiornato su iPhone.
**Vedo “La mappa 3D non può partire”?** Il browser ha la grafica 3D disattivata: in Chrome vai su Impostazioni → Sistema → attiva “Usa l’accelerazione grafica” e riavvia.

---

## Per sviluppatori
Tutta l’app è in un unico file: `index.html`. Il sorgente è `src/app.html`; le librerie vengono incluse da `build.py`.

```bash
npm install
python3 build.py   # rigenera index.html
```

Crediti: mappe © [OpenStreetMap](https://www.openstreetmap.org/copyright), [CARTO](https://carto.com/attributions), [OpenFreeMap](https://openfreemap.org), Esri · ricerca luoghi Nominatim · percorsi OSRM / FOSSGIS · aeroporti OurAirports (pubblico dominio) · librerie MapLibre GL (BSD-3), three.js (MIT), mp4-muxer (MIT), Lucide (ISC), bandiere flag-icons (MIT).
Le immagini di questa pagina usano una mappa di base semplificata (Natural Earth); nell’app la mappa è più dettagliata.
