# Camino del Cid from Vivar del Cid to Burgos

This English Knowledge Pack covers stage 1 of *El Destierro* in Burgos province, Spain. A walker and a road cyclist can ask about the same two towns and get the published distance for their mode. The publisher puts the walk at 13.02 km and the road ride at 11.88 km, a difference of 1.14 km. Each entry gives the route, the places it passes and its starting point. Catalog subject **14.05 Cartography and navigation**.

## Sources and editions

Consorcio Camino del Cid published all the sources below. The records were checked on **28 November 2026**. Each topic links to its own stage listing through the pack manifest, so an installed answer can show its source offline.

| Item used | Edition or identifier | Facts used |
|---|---|---|
| Walking stage listing | Live web listing, stage 1, as retrieved. The page gives no edition number. | From Vivar del Cid via Quintanilla Vivar and Villatoro to Burgos. The three legs are 1.54, 5.80 and 5.68 km, totalling **13.02 km**. [Walking stages](https://www.caminodelcid.org/rutas/el-destierro-senderismo-511618) |
| Road cycling stage listing | Live web listing, stage 1, as retrieved. The page gives no edition number. | The same four localities. The legs are 1.62, 4.63 and 5.63 km, totalling **11.88 km**. [Road cycling stages](https://www.caminodelcid.org/rutas/el-destierro-cicloturismo-516118) |
| Walking guide | September 2019, PDF page 4, credited to UTM Desarrollos | The Legua 0 marker in Vivar, rural paths, cycle paths and city pavements, and arrival at Burgos Cathedral. The stage sheet prints 13 km. [Walking guide](https://www.caminodelcid.org/sites/default/files/2024-08/guia-senderista-ruta-el-destierro-pdf.pdf) |
| Road cycling guide | September 2019, PDF page 3, credited to UTM Desarrollos | Asphalt and an optional cycle path in Burgos. The stage sheet prints 11.8 km. [Road cycling guide](https://www.caminodelcid.org/sites/default/files/2024-08/guia-cicloturista-carretera-ruta-el-destierropdf.pdf) |
| Walking GPX | Internal track name `CaminoCid_Senderista_01-ElDestierro_v7` | First track point in Vivar del Cid, latitude 42.425351, longitude −3.678456. [Walking track](https://www.caminodelcid.org/sites/default/files/2024-08/track-senderista-ruta-el-destierrogpx.gpx) |
| Road cycling GPX | Internal track name `CaminoCid_Cicloturista_01-ElDestierro_v6` | First track point in Vivar del Cid, latitude 42.425099, longitude −3.678349. [Road cycling track](https://www.caminodelcid.org/sites/default/files/2024-08/track-cicloturista-ruta-el-destierrogpx.gpx) |

The distance comparison uses the two web listings. The guides supply descriptions of the surface and landmarks. Both GPX files continue to Atienza. Their first point locates each start, but their last point belongs to a later stage. The entries identify the finish by place name.

### Places

The numbers below are the publisher's locality identifiers. They let a reviewer distinguish the city of Burgos, the province of Burgos and a named neighbourhood on the route without introducing a geographic catalog hierarchy.

| Locality | Role on this stage | Publisher's record |
|---|---|---|
| Vivar del Cid | Start of both variants | [520222](https://www.caminodelcid.org/localidades/vivar-del-cid-520222) |
| Quintanilla Vivar | Intermediate locality. Its former name is Quintanilla Morocisla. | [565922](https://www.caminodelcid.org/localidades/quintanilla-vivar-565922) |
| Villatoro | Intermediate locality, now a neighbourhood of the city of Burgos | [566522](https://www.caminodelcid.org/localidades/villatoro-566522) |
| Burgos | Destination city. The walking guide names the Cathedral as its finish. | [333322](https://www.caminodelcid.org/localidades/burgos-333322) |

### Attribution and reuse

The original English summaries are licensed under CC BY 4.0. The publisher's terms for its informational content ask users to credit www.caminodelcid.org, Consorcio Camino del Cid and any named author. The manifest carries those credits. The pack contains factual summaries and two point coordinates. The publisher retains its terms for the guides, maps, tracks and site. [Publisher's legal notice](https://www.caminodelcid.org/aviso-legal) · [License for the English summaries](https://creativecommons.org/licenses/by/4.0/)

## Install and try it

From the repository root on an AI-2 machine with the English Nomic embedding model installed, run

```sh
route_pack=camino-del-cid-vivar-burgos
ai-2 knowledge install "packs/$route_pack/$route_pack-r1.ai2pack"
ai-2 doc search --in "$route_pack" "How far is the road bike stage from Vivar del Cid to Burgos?"
```

In AI-2 Chat you can also open **Ask this collection** and select **Camino del Cid: Vivar del Cid to Burgos**. Include the endpoints when asking about a different travel mode. The pack describes the two published itineraries. A connection from another starting point requires a separate source.

## Rebuild

From this recipe directory, using a fresh collection, AI-2 0.31.0 and llama.cpp b12359, run

```sh
route_pack=camino-del-cid-vivar-burgos
ai-2 doc index --in "$route_pack" --embedder nomic-embed-text-v1.5 topics/*.txt
ai-2 knowledge export "$route_pack" --manifest manifest.yml -o "$route_pack-r1.ai2pack"
```

The reviewed revision contains two documents and six indexed parts. The catalog records the size and SHA-256 of the exported file under `packs/`.
