# ai2-help-de

AI-2 Hilfe: AI-2's own documentation in German, as a Knowledge Pack. It is the German translation of [`ai2-help`](../ai2-help) revision 5, document for document: the 16 manual pages (`pages/`) and the 16 topics (`topics/`). `names.tsv` pairs each English document with its German one.

It is built with the multilingual search model `nomic-embed-text-v2-moe`, which does not come on the AI-2 image, so this Knowledge Pack is a download from the catalog and AI-2 fetches that model with it (345 MB, once).

## How it was translated

- Every document was translated sentence by sentence, keeping the paragraphs of the English text. Commands, options, paths, placeholders and product names are left as they are.
- Names of buttons, menu entries and messages are the ones a German AI-2 shows, taken from AI-2's own interface text (`ai2/data/i18n/de.json` in the ai-2 repository) and its German guides. Names that AI-2 shows only in English (the boot menu, the icons of the live desktop, some command output) stay in English, with their meaning in German in parentheses.
- An independent second reading compared every line with its source. It found no change of meaning. Its findings were applied: one word for the AI engine throughout ("KI-Motor", as the interface says), "eine KI auf einem anderen Computer" where "entfernt" could be read as "removed", and wording.
- The English text it was translated from is revision 5 with the corrections that [`ai2-help-es`](../ai2-help-es) received after its content review: every command and configuration line the reader enters stands in a paragraph of its own, with its explanation in the sentence before it, the commands for another computer are preceded by the note on choosing a key of one's own, the package check also works on a system that is not in English, and the page on Knowledge Packs says what to do when the Wi-Fi network stays on or the computer does not return to its own. Here every row of the command tables is a paragraph as well. The table of the three Knowledge Packs that come with AI-2 has no sizes, as in the manual of ai-2 0.42.1.
- One difference from the English text: where it says that a route question needs "from ... to ..." and gives English words, the German gives "von ... nach ..." and German words, which the chat accepts too.

No native speaker outside the project has read it yet, and the German names of other programs (Firefox, the Xfce panel, the volume control, the network menu) were not checked on a German desktop. Corrections are welcome: [REVIEWING.md](../../REVIEWING.md) says how to report them.

## Rebuilding

```
ai-2 doc index --in ai2-help-de-r1 --embedder nomic-embed-text-v2-moe pages/*.txt topics/*.txt
ai-2 knowledge export ai2-help-de-r1 --manifest manifest.yml -o ai2-help-de-r1.ai2pack
```

When `ai2-help` gets a new revision, translate what changed and rebuild both from the same manual.

## Measured

Revision 1 (2026-12-28): 32 documents, 229 parts, built on a 2011 laptop with ai-2 0.42.2 and llama.cpp b13368 in 45 minutes.

The questions are the ones `ai2-help` revision 5 was measured with, put into German for this measurement, so they are not an outside set written by German speakers. "Accepted document" means a document written down beforehand as holding the answer; the columns say where it stands among the documents of this Knowledge Pack. The chat was replayed with this Knowledge Pack beside the three that come with AI-2.

| Questions in German | Accepted document first | In the first three | The chat shows a passage |
|---|---|---|---|
| The outside set of 20 | 15 | 20 | 5 |
| 17 ways of asking how to connect to Wi-Fi | 15 | 16 | 12 |
| 8 questions about reading on a phone | 8 | 8 | 2 |
| Wi-Fi connected with no internet, updating the system, no wireless networks shown | 3 | 3 | 2 |

None of the Wi-Fi questions shows the instructions for starting a Wi-Fi network: where the chat shows no passage, it offers the topic on connecting or asks the model. The chat shows a passage less often than for the English questions, because it shows one only when the passage stands clearly above the rest.

Two known misses among the Wi-Fi questions, kept as cases for a later revision: "Wie trete ich einem drahtlosen Netzwerk bei?" finds the topic on reading on a phone first and the topic on connecting second, and "wie komme ich ins Internet?" finds the topic on Wi-Fi that is connected with no internet first, with the topic on connecting outside the first three. The chat shows no passage for either.

With this Knowledge Pack installed, the same 40 of the 538 test questions (389 English, 142 Spanish, 7 German) get a passage as without it. The chat's response changes for 57 of them: for 53, questions in Spanish about subjects of the Spanish Knowledge Packs now get the suggestion to install that Knowledge Pack, which the chat makes only for a search model already in use on the computer. Of the other four, one loses a second passage, "how do I update the system" shows the German topic after the English one, one first aid question is offered two Knowledge Packs to look in where it was offered three, and for "do I need a lawyer to write a will" a health warning that did not belong there is gone, so the question goes to the model straight away where the chat waited for a click before.

## Reviewing

Anyone who knows the subject, or German, is welcome to check these documents. [REVIEWING.md](../../REVIEWING.md) says what to look for and how to report it.
