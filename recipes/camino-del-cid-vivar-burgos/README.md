# camino-del-cid-vivar-burgos

Stage 1 of *El Destierro* on the Camino del Cid, from Vivar del Cid to the city of Burgos in Burgos province, Spain, given twice: on foot (13.02 km) and by road bike (11.88 km, 1.14 km shorter). Each topic gives the distance, the climb, the estimated time, the surfaces, the starting point and the way in three legs, and says where the stage meets the N-623 road. For a walker or a road cyclist with no Internet connection (audience `general`). Catalog subject **14.05 Cartography and navigation**.

Written rather than extracted. The facts come from what the Consorcio Camino del Cid publishes, in our own words, read on 29 November 2026 and named in each topic where they are used:

| Item used | Edition or identifier | Facts used |
|---|---|---|
| Walking stage listing | Live web listing, stage 1, as retrieved. The page gives no edition number. | From Vivar del Cid via Quintanilla Vivar and Villatoro to Burgos. The three legs are 1.54, 5.80 and 5.68 km, totaling **13.02 km**. [Walking stages](https://www.caminodelcid.org/rutas/el-destierro-senderismo-511618) |
| Road cycling stage listing | Live web listing, stage 1, as retrieved. The page gives no edition number. | The same four localities. The legs are 1.62, 4.63 and 5.63 km, totaling **11.88 km**. [Road cycling stages](https://www.caminodelcid.org/rutas/el-destierro-cicloturismo-516118) |
| Walking guide | September 2019, PDF page 4, credited to UTM Desarrollos | The Legua 0 marker in Vivar, the way in three legs, the crossing of the N-623 "con mucha precaución", the surfaces, 90 m of climb, 70 m of descent, 2 h 40 min, low difficulty, the stretch through Burgos not waymarked, and the finish at Burgos Cathedral. The stage sheet prints 13 km. [Walking guide](https://www.caminodelcid.org/sites/default/files/2024-08/guia-senderista-ruta-el-destierro-pdf.pdf) |
| Road cycling guide | September 2019, PDF page 3, credited to UTM Desarrollos | The stage on the N-623 (two lanes, shoulder, well-kept surface, "Tráfico: Alto"), the optional cycle path into Burgos from the roundabout before Villatoro, 90 m of climb, 70 m of descent, 1 h, easy, waymarking planned. The stage sheet prints 11.8 km. [Road cycling guide](https://www.caminodelcid.org/sites/default/files/2024-08/guia-cicloturista-carretera-ruta-el-destierropdf.pdf) |
| Walking GPX | Internal track name `CaminoCid_Senderista_01-ElDestierro_v7` | First track point in Vivar del Cid, latitude 42.425351, longitude −3.678456. [Walking track](https://www.caminodelcid.org/sites/default/files/2024-08/track-senderista-ruta-el-destierrogpx.gpx) |
| Road cycling GPX | Internal track name `CaminoCid_Cicloturista_01-ElDestierro_v6` | First track point in Vivar del Cid, latitude 42.425099, longitude −3.678349. [Road cycling track](https://www.caminodelcid.org/sites/default/files/2024-08/track-cicloturista-ruta-el-destierrogpx.gpx) |

The distance comparison uses the two web listings, and the 1.14 km difference is our own subtraction. Both GPX files continue to Atienza. Their first point locates each start, but their last point belongs to a later stage, so the topics identify the finish by place name.

The numbers below are the publisher's locality identifiers. They tell the city of Burgos, the province of Burgos and a named neighborhood on the route apart.

| Locality | Role on this stage | Publisher's record |
|---|---|---|
| Vivar del Cid | Start of both variants | [520222](https://www.caminodelcid.org/localidades/vivar-del-cid-520222) |
| Quintanilla Vivar | Intermediate locality. Its former name is Quintanilla Morocisla. | [565922](https://www.caminodelcid.org/localidades/quintanilla-vivar-565922) |
| Villatoro | Intermediate locality, now a neighborhood of the city of Burgos | [566522](https://www.caminodelcid.org/localidades/villatoro-566522) |
| Burgos | Destination city. The walking guide names the Cathedral as its finish. | [333322](https://www.caminodelcid.org/localidades/burgos-333322) |

The topics are MIT licensed, like the rest of the project. The publisher's terms for its informational content ask users to credit www.caminodelcid.org, the Consorcio Camino del Cid and any named author, and the manifest carries those credits. The publisher retains its terms for the guides, maps, tracks and site, none of which is in this Knowledge Pack. [Publisher's legal notice](https://www.caminodelcid.org/aviso-legal)

Nobody walked or rode the stage to write these topics, and the Consorcio Camino del Cid did not write or endorse them.

There are no telephone numbers here, or in any Knowledge Pack.

## Rebuilding

```
ai-2 doc index --in camino-del-cid-vivar-burgos --embedder nomic-embed-text-v1.5 topics/*.txt
ai-2 knowledge export camino-del-cid-vivar-burgos --manifest manifest.yml -o camino-del-cid-vivar-burgos.ai2pack
```

## Measured

Built on 2026-11-30 with ai-2 0.31.0: 4 documents, 26 parts. An outside question set, written by someone who had seen only the list of topic titles, searched with `ai-2 doc search` on the built Knowledge Pack. All 20 questions were kept and none was changed: top-1 13/20, top-3 19/20.

Six found their topic second or third: "is the path to burgos on foot well signposted" and "Where does the walking route finish in Burgos?" found the walking topic after the road cycling topic; "any climbs on the ride from vivar to burgos", "can i do this stage on a road bike with thin tyres" and "is the cycling road route different from the walkers path" found the road cycling topic after the walking topic, Start here or About; and "what is this collection about" found Start here after About. One did not find its topic in the top three: "what kind of ground is the walking trail, dirt track or pavement" found the road cycling topic, Start here and About. The two route topics share their place names and much of their wording, which is why one is often found for the other.

## House style

- One subject per file, first line the title, then the search terms people would type.
- Every topic says "Written for AI-2, for walkers and road cyclists. Not checked on the ground, and not reviewed by the Consorcio Camino del Cid."
- Search shows passages of about 110 words, so each section is written to be understood without the ones before it.
- The two route topics open with a SHORT ANSWER that gives the distance for that way of travel.
- Where a way meets the N-623, the topic says so in a section of its own and repeats what the publisher's guide says about it.
- Every figure names the listing or guide it comes from. The guides date from September 2019, and each route topic says so.
- Nothing that changes often: no places to sleep or eat, shops, opening hours, prices, transport or population figures.
- No map, no track and no text taken from the guides.

## Reviewing

Anyone who knows the stage is welcome to check these topics. [REVIEWING.md](../../REVIEWING.md) says what to look for and how to report it. Check especially the crossing of the N-623 on foot, the traffic and the shoulder on the N-623 by bike, the cycle path into Burgos, and whether the waymarks the 2019 guides describe are there today.

Hispanopedia compared the distances, legs, localities, guide pages and starting points of revision 1 with the publisher's pages. No guide, walker or cyclist who knows the stage has reviewed this Knowledge Pack.
