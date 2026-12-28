# ai2-help-de

AI-2 Hilfe: AI-2's own documentation in German, as a Knowledge Pack. It is the German translation of [`ai2-help`](../ai2-help) revision 5, document for document: the 16 manual pages (`pages/`) and the 16 topics (`topics/`). `names.tsv` pairs each English document with its German one.

It is built with the multilingual search model `nomic-embed-text-v2-moe`, which does not come on the AI-2 image, so this Knowledge Pack is a download from the catalog and AI-2 fetches that model with it (345 MB, once).

## How it was translated

- Every document was translated sentence by sentence, keeping the paragraphs of the English text. Commands, options, paths, placeholders and product names are left as they are.
- Names of buttons, menu entries and messages are the ones a German AI-2 shows, taken from AI-2's own interface text (`ai2/data/i18n/de.json` in the ai-2 repository) and its German guides. Names that AI-2 shows only in English (the boot menu, the icons of the live desktop, some command output) stay in English, with their meaning in German in parentheses.
- An independent second reading compared every line with its source. It found no change of meaning. Its findings were applied: one word for the AI engine throughout ("KI-Motor", as the interface says), "eine KI auf einem anderen Computer" where "entfernt" could be read as "removed", and wording.
- The English text it was translated from is revision 5 with the corrections that [`ai2-help-es`](../ai2-help-es) received after its content review: every command and configuration line the reader enters stands in a paragraph of its own, with its explanation in the sentence before it, the commands for another computer are preceded by the note on choosing a key of one's own, the package check also works on a system that is not in English, and the page on Knowledge Packs says what to do when the Wi-Fi network stays on or the computer does not return to its own. Here every row of the command tables is a paragraph as well. The table of the three Knowledge Packs that come with AI-2 has no sizes, as in the manual of ai-2 0.42.1.
- Differences from the English text: where it says that a route question needs "from ... to ..." and gives English words, the German gives "von ... nach ..." with German words and German follow-up questions, and adds that the question should say how you travel ("zu Fuß", "mit dem Fahrrad", "mit dem Auto"), because "fahren" by itself does not choose the car. If you leave out the travel mode, the first route is on foot. A question immediately following a route keeps its travel mode. The content review tried these questions in the chat with a real map. The topic on connecting to Wi-Fi has wording of its own, chosen in the content review so that questions about joining a network find it and not the instructions for starting one. The page on Knowledge Packs points to a Knowledge Pack in the reader's language where the English names a Spanish one.

No native speaker outside the project has read it yet, and the German names of other programs (Firefox, the Xfce panel, the volume control, the network menu) were not checked on a German desktop. Corrections are welcome: [REVIEWING.md](../../REVIEWING.md) says how to report them.

## Rebuilding

```
ai-2 doc index --in ai2-help-de-r2 --embedder nomic-embed-text-v2-moe pages/*.txt topics/*.txt
ai-2 knowledge export ai2-help-de-r2 --manifest manifest.yml -o ai2-help-de-r2.ai2pack
```

When `ai2-help` gets a new revision, translate what changed and rebuild both from the same manual.

## Measured

Revision 2 (2026-12-28): 32 documents, 229 parts, built on a 2011 laptop with ai-2 0.42.3 and llama.cpp b13368 in 46 minutes. It corrects one statement of revision 1 in the page and the two topics on routes, after a second content review: a route question with no travel mode is on foot only for the first route, and a question right after a route keeps that route's travel mode. Revision 1 had been built with ai-2 0.42.2 the same day. The figures below are those of revision 2, and they are the same as revision 1's except for one question of the outside set, "AI-2 sagt, das Modell, das ich möchte, passt nicht auf diesen Rechner, was kann ich tun?", for which the chat offered a topic to open and now asks the model.

The questions are the ones `ai2-help` revision 5 was measured with, put into German for this measurement, so they are not an outside set written by German speakers. "Accepted document" means a document written down beforehand as holding the answer; the columns say where it stands among the documents of this Knowledge Pack. The chat was replayed with this Knowledge Pack beside the three that come with AI-2.

| Questions in German | Accepted document first | In the first three | The chat shows a passage |
|---|---|---|---|
| The outside set of 20 | 15 | 20 | 5 |
| 17 ways of asking how to connect to Wi-Fi | 17 | 17 | 14 |
| 8 questions about reading on a phone | 8 | 8 | 2 |
| Wi-Fi connected with no internet, updating the system, no wireless networks shown | 3 | 3 | 2 |

None of the Wi-Fi questions shows the instructions for starting a Wi-Fi network, in the first passage or in a second one: where the chat shows no passage, it offers the topic on connecting or asks the model. The chat shows a passage less often than for the English questions, because it shows one only when the passage stands clearly above the rest.

A first build of this revision was replaced before publishing, after the content review found that "Wie stelle ich eine WLAN-Verbindung her?" showed the passage on starting a Wi-Fi network as a second passage, and that two of the 17 questions did not find the topic on connecting first. With the topic's present wording that question shows the connecting passage alone. It is kept as a case for later revisions, with "Wie richte ich eine Internetverbindung ein?", "Wie verbinde ich mich mit dem Schulnetz?" (both find the topic on connecting first) and "Ich habe schon WLAN. Wie kann ich meine Wissenspakete teilen?" (still finds the topic on reading on a phone first). The wording was chosen with the 17 questions in view, so their figures describe the known cases only.

Known limits: for "WLAN verbinden wie", "wie komme ich ins Internet?" and "Wie richte ich eine Internetverbindung ein?" the search finds the topic on connecting first, but the chat shows no passage and asks the model.

With this Knowledge Pack installed, the same 40 of the 538 test questions (389 English, 142 Spanish, 7 German) get a passage as without it. The chat's response changes for 57 of them: for 53, questions in Spanish about subjects of the Spanish Knowledge Packs now get the suggestion to install that Knowledge Pack, which the chat makes only for a search model already in use on the computer. Of the other four, one loses a second passage, "how do I update the system" shows the German topic after the English one, one first aid question is offered two Knowledge Packs to look in where it was offered three, and for "do I need a lawyer to write a will" a health warning that did not belong there is gone, so the question goes to the model straight away where the chat waited for a click before.

## Reviewing

Anyone who knows the subject, or German, is welcome to check these documents. [REVIEWING.md](../../REVIEWING.md) says what to look for and how to report it.
