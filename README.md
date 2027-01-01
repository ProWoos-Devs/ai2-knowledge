# AI-2 Knowledge Packs

A Knowledge Pack is a set of documents that an [AI-2](https://github.com/ProWoos-Devs/ai-2) machine can search and answer from, offline, with the source of every answer named. One file holds the documents and the search index, so the slow part, indexing, happens on a fast computer and an old laptop only has to read the result.

## Why Knowledge Packs

About [2.2 billion people](https://www.itu.int/itu-d/reports/statistics/facts-figures-2025/) do not use the Internet, most of them in low- and middle-income countries, and in low-income countries only [23 percent](https://www.itu.int/itu-d/reports/statistics/2025/10/15/ff25-internet-use/) of people are online (ITU, Facts and Figures 2025). A school, a clinic or a family in that position may still have a computer, often an old donated one. What it lacks is a way to look things up.

Knowledge Packs are made for that. Each one covers a subject, such as first aid, safe water, basic mathematics for children or using Linux. You install it once, from this catalog while you have a connection or from a file someone hands you, and from then on it answers questions with no network at all. The hardest case is the one we design for: no grid, no Internet, laptops charged from solar panels, and no way to download a correction.

That is also why a Knowledge Pack answers with the original passage and names its source, instead of writing an answer. A small model on an old laptop can invent things, and when the question is about a choking baby or dirty water, an invented answer is worse than none. What you read is what the authors wrote, and you can see where it came from.

Anyone can build a Knowledge Pack from their own documents, so a community can put its own knowledge on its own machines, such as a school's lessons, a clinic's procedures or local farming practice.

**This repository is the community catalog.** It is where packs are listed, where you get them, and where you share one you made. Anyone can add a pack. The AI-2 project's own packs are listed here next to everyone else's.

## Get a pack

The packs are also listed on the [catalog page](https://prowoos-devs.github.io/ai2-knowledge/), with a search box and filters by language and audience. It is made from the same catalog as the table below.

<!-- catalog:start -->
| Pack | Subject | What is in it | Made by | Language | Size | License | File |
|---|---|---|---|---|---|---|---|
| `using-a-computer` | Computing, for children (6 to 9, 10 to 12) | Seventeen topics for children of 6 to 12 using a computer for the first time, from the mouse, the keyboard and windows to files, saving, USB sticks, passwords and staying safe online, written for AI-2, not reviewed by a teacher | [ProWoos-Devs](https://github.com/ProWoos-Devs) | en | 308 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/using-a-computer/using-a-computer-r1.ai2pack) |
| `php-essentials` | Programming | Everyday PHP tasks, errors and secure coding, written for AI-2, not reviewed by an outside PHP developer | [ProWoos-Devs](https://github.com/ProWoos-Devs) | en | 237 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/php-essentials/php-essentials-r1.ai2pack) |
| `ai2-help` | Operating systems | AI-2's own documentation, the wiki pages plus topics written for the questions people ask | [ProWoos-Devs](https://github.com/ProWoos-Devs) | en | 690 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/ai2-help/ai2-help-r5.ai2pack) |
| `ai2-help-de` | Operating systems | AI-2's own documentation in German, the manual pages and the topics of AI-2 Help translated document for document | [ProWoos-Devs](https://github.com/ProWoos-Devs) | de | 723 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/ai2-help-de/ai2-help-de-r2.ai2pack) |
| `ai2-help-es` | Operating systems | AI-2's own documentation in Spanish, the manual pages and the topics of AI-2 Help translated document for document | [ProWoos-Devs](https://github.com/ProWoos-Devs) | es | 774 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/ai2-help-es/ai2-help-es-r1.ai2pack) |
| `linux-essentials` | Operating systems | Twenty everyday tasks on a Linux machine, written for AI-2 (runit, not systemd) | [ProWoos-Devs](https://github.com/ProWoos-Devs) | en | 125 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/linux-essentials/linux-essentials-r2.ai2pack) |
| `mysql-mariadb-essentials` | Databases | Everyday MySQL and MariaDB tasks and errors, written for AI-2, not reviewed by an outside database administrator | [ProWoos-Devs](https://github.com/ProWoos-Devs) | en | 251 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/mysql-mariadb-essentials/mysql-mariadb-essentials-r1.ai2pack) |
| `real8-finanzas-es` | Finance and banking | Basic household money in Spanish, ordering money when it does not stretch, a simple budget, saving little by little, debt and interest, the full cost of sending money abroad and recognizing scams, each with what works without a bank, written by REAL8 from CFPB, FTC, OCC and FBI sources, not reviewed by a financial adviser | [REAL8-crypto](https://github.com/REAL8-crypto) | es | 250 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/real8-finanzas-es/real8-finanzas-es-r1.ai2pack) |
| `real8-stellar-es` | Finance and banking | REAL8 and the Stellar network for beginners in Spanish, wallets and secret keys, payments, trustlines, swaps, liquidity pools, cash in and out through MoneyGram, mistakes that cannot be undone and crypto scams, written by REAL8 about its own project from its course, the Stellar docs, Circle and the FTC, with no investment advice | [REAL8-crypto](https://github.com/REAL8-crypto) | es | 371 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/real8-stellar-es/real8-stellar-es-r1.ai2pack) |
| `basic-math` | Mathematics, for children (6 to 9, 10 to 12) | Thirteen topics of basic mathematics for children of 6 to 12, from counting and place value to fractions, percentages and telling time, not reviewed by a teacher | [ProWoos-Devs](https://github.com/ProWoos-Devs) | en | 233 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/basic-math/basic-math-r1.ai2pack) |
| `basic-physics` | Physics, for children (6 to 9, 10 to 12) | Fourteen topics of basic physics for children of 6 to 12, from forces and gravity to light, sound, electricity and magnets, with things to try, not reviewed by a teacher or physicist | [ProWoos-Devs](https://github.com/ProWoos-Devs) | en | 274 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/basic-physics/basic-physics-r1.ai2pack) |
| `living-things` | Biology, for children (6 to 9, 10 to 12) | Fourteen topics on living and nonliving things, cells, plants, animals, habitats, food webs, the senses and how the body moves, pumps blood, breathes and digests, for children of 6 to 12 with parents and teachers helping, written from United States agency sources, not reviewed by a teacher or clinician | [ProWoos-Devs](https://github.com/ProWoos-Devs) | en | 331 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/living-things/living-things-r1.ai2pack) |
| `first-aid` | First aid and emergency care | What to do in eleven medical emergencies with no training and possibly no help coming, written from IFRC 2025, not reviewed by a clinician | [ProWoos-Devs](https://github.com/ProWoos-Devs) | en | 384 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/first-aid/first-aid-r3.ai2pack) |
| `health-hygiene` | Water, sanitation and hygiene, for children (6 to 9, 10 to 12) | Fifteen topics on washing, teeth, safe water and food, eating, sleep, play and what to do when ill, for children of 6 to 12 with parents and teachers helping, written from CDC, NIH and WHO sources, not reviewed by a teacher or clinician | [ProWoos-Devs](https://github.com/ProWoos-Devs) | en | 347 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/health-hygiene/health-hygiene-r2.ai2pack) |
| `water-sanitation` | Water, sanitation and hygiene | Safe water and sanitation with no services and possibly no help coming, from boiling and bleach to cleaning a flooded well and building a latrine, written from WHO sources, not reviewed by a specialist | [ProWoos-Devs](https://github.com/ProWoos-Devs) | en | 321 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/water-sanitation/water-sanitation-r3.ai2pack) |
| `camino-del-cid-vivar-burgos` | Cartography and navigation | Stage one of El Destierro on the Camino del Cid, from Vivar del Cid to Burgos in Spain, on foot and by road bike, with the distance, climb, estimated time, surfaces and starting point of each, and where each meets the N-623 road, written for AI-2 from what the Consorcio Camino del Cid publishes, not checked on the ground | [ProWoos-Devs](https://github.com/ProWoos-Devs) | en | 81 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/camino-del-cid-vivar-burgos/camino-del-cid-vivar-burgos-r2.ai2pack) |
| `everyday` | Countries and territories | 196 countries with their capitals, currencies, official languages and country codes, from Wikidata | [ProWoos-Devs](https://github.com/ProWoos-Devs) | en | 578 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/everyday/everyday-r3.ai2pack) |
| `historia-hispanica-mitos-es` | Thematic history | Forty questions about the history of Spain and the Hispanic world in Spanish, each opening with the common myths and the fact beside them, the Leyenda Negra, the conquests, the laws on the Indians, encomienda and mita, slavery, the Inquisition, viceroyalties, science and voyages, wars and battles, written by Hispanopedia from its own encyclopedia with a source on every fact and the gaps stated | [hispanopedia-admin](https://github.com/hispanopedia-admin) | es | 2.9 MB | CC-BY-SA-4.0 | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/historia-hispanica-mitos-es/historia-hispanica-mitos-es-r1.ai2pack) |
| `food-without-power` | Food preservation and storage | Keeping food safe when the refrigerator and freezer have no power, for a household with no connection and possibly no help on the way, from getting ready and the hours while the power is off to a cool box, what to keep and what to throw out, food that keeps, judging food with no thermometer, floods, fires, baby formula and cleaning a refrigerator, written for AI-2 from United States government food safety pages, not reviewed by a food safety specialist | [ProWoos-Devs](https://github.com/ProWoos-Devs) | en | 406 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/food-without-power/food-without-power-r4.ai2pack) |
| `staying-warm-safely` | Shelter, heating and cooling | Staying warm at home when the power, gas or heating has stopped, for a household with no connection and possibly no help on the way, from carbon monoxide, what must never be burned indoors, generators, alarms, heaters and keeping the heat in to dressing for the cold, babies and older people, hypothermia and frostbite, written for AI-2 from United States government pages, not reviewed by a fire safety or health specialist | [ProWoos-Devs](https://github.com/ProWoos-Devs) | en | 307 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/staying-warm-safely/staying-warm-safely-r2.ai2pack) |
| `looking-after-a-laptop` | Tools and repairs | Keeping old laptops working where there is no technician, from where to use and keep them, heat, dust, spills and charging safely to the battery and when to stop using it, getting rid of old batteries, a laptop that will not start and checking its health with ai-2 doctor, written for AI-2, not reviewed by a repair technician | [ProWoos-Devs](https://github.com/ProWoos-Devs) | en | 237 KB | MIT | [download](https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/looking-after-a-laptop/looking-after-a-laptop-r1.ai2pack) |
<!-- catalog:end -->

On an AI-2 machine there is nothing to download by hand:

```
ai-2 knowledge available                 the packs your AI-2 can install by name
ai-2 knowledge install ID                fetch one and check it against the catalog
ai-2 knowledge install FILE.ai2pack      install a file you downloaded from the table above
ai-2 doc search "how do I find a big file?"   ask, and get passages with their source
```

`ai-2 knowledge available` reads the copy of this catalog that your `ai-2` release carries, so a pack added here after that release is listed by name from the next `ai-2` release on, and installs from its file until then. A newer revision of a pack your `ai-2` already knows is different: the file is checked against the revision your catalog names and refused, so it comes with the next `ai-2` release, which brings the refreshed catalog. Until then `ai-2 knowledge install ID` gives you the revision your release knows. An AI-2 installed from the ISO of 2026-09-16 or later already has `ai2-help`, `linux-essentials` and `everyday` on it, with the embedding model they need. Applications > AI-2 > Knowledge Packs asks them.

## Share a pack

Made one from your own documents, a manual, a body of public text? **[CONTRIBUTING.md](CONTRIBUTING.md) walks the whole way**, from a folder of text to a merged entry: building it, adding the file to your pull request, the entry to add to [`catalog/community.yml`](catalog/community.yml), and what to do when CI complains. The summary is under [Contributing a pack](#contributing-a-pack) below.

Besides the catalog, this repository holds the recipes that build the project's own packs (`recipes/`) and the tools that check every entry (`tools/`).

## What is inside a pack

A `.ai2pack` file is a zip with exactly two members.

- `index.sqlite`, the documents cut into parts of about 110 words, each part stored with its text, its page or position, and the vector that makes it findable.
- `manifest.yml`, which says what the pack is: id, version, title, languages, license, attribution, what was changed from the original, the sources with their URLs, the embedding model with the SHA-256 of its file, and the SHA-256 of the index.

The embedding model matters. Vectors only compare with vectors made by the same model, so a pack names the model it was built with, and AI-2 refuses a pack built with anything it does not have in its catalog.

## Building a pack

You need AI-2 (or the `ai-2` tool from its repository) and enough patience for the indexing, which runs at a few parts per second on an old machine and much faster on a recent one.

1. **Collect the text.** Plain text files, one per document, or PDFs. What the documents say matters more than how many there are.
2. **Index them into a collection**, naming the embedding model.
   ```
   ai-2 doc index --in mypack --embedder nomic-embed-text-v1.5 /path/to/*.txt
   ```
   `nomic-embed-text-v1.5` is the model for an English pack. It is 85 MB and is already on every machine installed from an AI-2 ISO. Without `--embedder`, AI-2 picks the model from the RAM of the machine doing the indexing, and a machine with enough memory picks the multilingual `nomic-embed-text-v2-moe`. A pack can only ever be searched with the model that built it, so a pack built that way makes everyone who installs it download 345 MB. For a pack in another language, name `nomic-embed-text-v2-moe` on purpose. `ai-2 doc list` shows which model a collection used.

   A collection keeps the model it was built with, so this is decided once, when the collection is new. `--embedder` needs `ai-2` 0.18.1 or later.
3. **Write a manifest** with the descriptive fields (see `recipes/everyday/manifest.yml` for a complete one). It carries `revision`, a whole number, and **that is the one the code reads**: the catalog entry only repeats it. Leave it at 1 for a first release and raise it in the manifest, then in the catalog entry, for every rebuild you publish. CI compares the two and fails if they disagree.
4. **Export the pack.**
   ```
   ai-2 knowledge export mypack --manifest manifest.yml -o mypack.ai2pack
   ```
   The line it prints names the embedder it recorded. If that is not the one you meant, fix it before publishing, not after: a pack's embedder cannot be changed without indexing again.
5. **Try it** on another machine: `ai-2 knowledge install mypack.ai2pack`, then ask it the ten questions you most expect people to ask.

### What makes a pack answer well, measured

These are not style preferences. They come from measurements recorded in the AI-2 project (2026-09-15 and 2026-09-16), on Spanish legal prose, Python documentation, manual pages and Wikidata-derived facts.

- **Write for the question, not for the reference shelf.** Topics phrased as tasks ("How do I stop a program that has frozen?") answered 15 of 15 questions asked in everyday words. The Python documentation, which is written as reference, answered 6 of 14 of the equivalent questions. The same machinery, very different text.
- **Keep a part self-contained.** A part is about 110 words. If the answer only makes sense together with the heading three screens above it, it will be retrieved without that heading.
- **Say the thing, then explain it.** The first sentence of a part is what gets matched.
- **Spell out the names people type.** A part about the złoty should also contain "zloty", and one about a code should contain the code itself. Retrieval by meaning is weak exactly where an exact string is strong.
- **Do not prefix parts with their section headings.** It was tried and it made retrieval worse, because the heading takes over the match.

## Contributing a pack

**First time? [CONTRIBUTING.md](CONTRIBUTING.md) walks the whole way**, from a folder of text to a merged entry, including where the file goes and what to do when CI complains. The rest of this section is the summary.

Open a pull request that adds one entry to `catalog/community.yml` and the file itself at `packs/my-pack/my-pack-r1.ai2pack`, where `r1` is its revision. Every Knowledge Pack's file lives in this repository; a file hosted anywhere else is not listed. A file may be up to 10 MB.

An entry looks like this:

```yaml
- id: my-pack
  title: What it is, in a few words
  description: One sentence for the table above (optional)
  version: "2026-09-16"
  languages: [en]
  license: CC-BY-4.0
  attribution: "Text from ..., used under CC BY 4.0."
  embedder: nomic-embed-text-v1.5
  url: https://raw.githubusercontent.com/ProWoos-Devs/ai2-knowledge/main/packs/my-pack/my-pack-r1.ai2pack
  size_bytes: 1234567
  sha256: <64 hex characters>
  documents: 120
  parts: 480
  revision: 1          # required; the number the code orders by, and the manifest's copy is the one that counts
  built_with: ai-2 0.17.0
  contact: your GitHub handle   # required; who made the pack and answers for it
  categories: ['01.04.04']      # required; codes from catalog/categories.yml, the first is where it is listed
  audience: general             # or children, which then names its ages
```

Checked by CI on the pull request, with `tools/validate-catalog.py --install`:

- the entry is complete and names who made the pack, its categories, audience and ages are ones [`catalog/categories.yml`](catalog/categories.yml) lists, the license is one this catalog carries, and the `id` is not already taken (ids are global, so one pack can never be installed in place of another)
- the table at the top of this page is the catalog (`tools/render-catalog.py` writes it; run it after adding your entry)
- the file in `packs/` is where its id and revision say and matches `size_bytes` and `sha256`, and is no larger than 10 MB
- **AI-2 itself installs the file** on a clean machine, at the pinned version the workflow names, and then the manifest inside the installed pack is compared with the catalog entry, id, title, version, revision, license, languages, embedder, document and part counts. The hash only proves the bytes are the ones the entry described; this is what proves the description true
- the installed index really holds the number of parts the manifest claims
- the attribution the license requires is in the manifest, which is where AI-2 reads it from when it prints an answer, and for Apache-2.0 and GFDL the license text is inside the pack as a document, because those two require the recipient to receive the license itself

Checked by a person:

- a rebuild of a pack already in the catalog raises its `revision`, because AI-2 orders packs by that number and refuses an older one (a `version` string is for people to read, not for code to compare)
- the pack is what it says it is (someone reads a few of its parts)
- a GFDL pack is read for the obligations the tooling cannot describe (invariant sections, history, a transparent copy); if the content is available under another license on the list, that is the easier road

What is not checked: whether the contents are correct, and whether you have met your license's obligations, which remain yours. That is the same for every entry, the project's own included: what the catalog promises is "the file is the one the entry describes, and AI-2 installs it". Who made a pack is in its entry, and that is what a person goes by.

### How trust works

One catalog, and every entry is treated the same by the tool.

- Each `ai-2` release carries a copy of this catalog inside the signed package. `ai-2 knowledge install ID` resolves a name **only** against that copy, so the SHA-256 it checks the download against is covered by the repository key. Nothing is fetched by name from a list that arrived over the network.
- A pack that is not in the copy your `ai-2` carries (merged here since, or never submitted) is installed from its file, which the person fetched themselves.
- AI-2 records where every installed pack came from and prints it in `ai-2 knowledge list`, so "from the catalog", "from the AI-2 installation image" and "from a file" stay distinguishable on the machine long after the install.
- Nothing updates itself. `ai-2 knowledge available` says when a newer revision exists; installing it is a decision a person makes.
- Removing an entry from this catalog stops new installs. It does not reach onto anyone's machine: a pack already installed stays until its owner runs `ai-2 knowledge remove`. A distro that can delete a user's documents from a repository edit is not one we want to ship.

### Licenses

Only content that may be redistributed, and **a license being on the list is not the same as its obligations being met**. Public domain and CC0 are simplest; CC BY and CC BY-SA work with the attribution in the manifest, where AI-2 shows it with every answer. Apache-2.0 and GFDL require the recipient to receive the license itself, so those packs carry its text as a document, and a GFDL pack is read by a person for the rest. MIT, PSF and OGL require their notice to be preserved, which for content that is not yours means carrying it in the pack. Non-commercial and no-derivatives licenses cannot go in the catalog, and neither can anything you do not have the right to redistribute. Chunking and indexing count as modification, so a pack says so in its manifest. The per-license detail is in [CONTRIBUTING.md](CONTRIBUTING.md#1-pick-content-you-are-allowed-to-redistribute).

## The packs made by the AI-2 project

Fifteen, kept in [`packs/`](packs/) and listed in the catalog like any other pack.

| Pack | Recipe | License |
|---|---|---|
| `ai2-help` | `recipes/ai2-help` | MIT |
| `ai2-help-de` | `recipes/ai2-help-de` | MIT |
| `ai2-help-es` | `recipes/ai2-help-es` | MIT |
| `linux-essentials` | `recipes/linux-essentials` | MIT |
| `everyday` | `recipes/everyday` | MIT, facts from [Wikidata](https://www.wikidata.org/wiki/Wikidata:Licensing) |
| `first-aid` | `recipes/first-aid` | MIT, written from the IFRC guidelines 2025 |
| `water-sanitation` | `recipes/water-sanitation` | MIT, written from WHO, WEDC, Eawag, US EPA and Sphere sources |
| `basic-math` | `recipes/basic-math` | MIT |
| `basic-physics` | `recipes/basic-physics` | MIT |
| `health-hygiene` | `recipes/health-hygiene` | MIT, written from CDC, NIH, HHS, FDA, WHO and American Dental Association sources |
| `living-things` | `recipes/living-things` | MIT, written from United States agency sources (National Park Service, Fish & Wildlife Service, USDA, NOAA, NIH, NASA, Department of Energy) |
| `php-essentials` | `recipes/php-essentials` | MIT |
| `mysql-mariadb-essentials` | `recipes/mysql-mariadb-essentials` | MIT |
| `using-a-computer` | `recipes/using-a-computer` | MIT, the password, USB stick and online-safety advice written from CISA and FTC sources |
| `looking-after-a-laptop` | `recipes/looking-after-a-laptop` | MIT, the safety advice written from U.S. Fire Administration, EPA and CDC sources |

Each recipe holds what built it (a query or a topic set), the renderer where there is one, the rules and the manifest, so anyone can rebuild a pack and compare it with what was published. Measured with question sets written by someone who had not read the packs, 20 questions each, right answer first: everyday 20/20 (on revision 2, before telephone codes were removed), linux-essentials 19/20, ai2-help 18/20, first-aid 14/20, water-sanitation 17/22 on a set of 22, basic-math 18/20, basic-physics 19/20 (18/19 leaving out one question its text was later changed for), health-hygiene 19/20, living-things 16/21 on a set of 21, php-essentials 17/20, mysql-mariadb-essentials 13/20, using-a-computer 15/20, and looking-after-a-laptop 17/20.

Wikidata is collaboratively edited, so a rebuild of `everyday` is never published without reading the diff. Its renderer writes everything a person should check to `flags.txt`: 22 entries of 196 on the 2026-09-16 snapshot, all of them real (seven countries with several currencies in circulation, six with more than one capital, two labels Wikidata has no English word for, two part-qualified overrides, two entities that are not countries for this purpose, the United States with no federal official language, and the Kingdom of the Netherlands with no currency of its own in the data). The statement rules behind those numbers are in `recipes/everyday/README.md` and were settled in #1.

Revision 2 gave the packs their paragraphs back without re-embedding anything: `tools/restore-paragraphs.py` re-cut each source, required it to match the stored text part for part, and replaced only the text, so every vector, and with it every score above, is unchanged. The same tool brings any pack built before ai-2 0.18.6 up to date from its sources.

Facts that change with the world (populations, prices, who holds an office) do not go in the project's own packs. They are wrong the moment they are stale, and a pack shipped on an ISO can sit on a machine for years. Advice that could put someone's health or life at risk is written only from a named source, and the text says who has not reviewed it. Secure-coding practice in a programming pack, such as escaping output or storing passwords, is not that kind of advice, and the project's own programming packs include it.
