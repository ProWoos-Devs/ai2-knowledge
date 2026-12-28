# ai2-help-es

Ayuda de AI-2: AI-2's own documentation in Spanish, as a Knowledge Pack. It is the Spanish translation of [`ai2-help`](../ai2-help) revision 5, document for document: the 16 manual pages (`pages/`) and the 16 topics (`topics/`). `names.tsv` pairs each English document with its Spanish one.

It is built with the multilingual search model `nomic-embed-text-v2-moe`, which does not come on the AI-2 image, so this Knowledge Pack is a download from the catalog and AI-2 fetches that model with it (345 MB, once).

## How it was translated

- Every document was translated sentence by sentence, keeping the paragraphs of the English text. Commands, options, paths, placeholders and product names are left as they are.
- Names of buttons, menu entries and messages are the ones a Spanish AI-2 shows, taken from AI-2's own interface text (`ai2/data/i18n/es.json` in the ai-2 repository). Names that AI-2 shows only in English (the boot menu, the icons of the live desktop, some command output) stay in English, with their meaning in Spanish in parentheses.
- An independent second reading compared every line with its source. It found no change of meaning. Its findings were applied: the names of the installer's disk options, the English-only names above, and wording.
- One difference from the English revision 5: the table of the three Knowledge Packs that come with AI-2 has no sizes, as in the manual of ai-2 0.42.1.

No native speaker outside the project has read it yet. Corrections are welcome: [REVIEWING.md](../../REVIEWING.md) says how to report them.

## Rebuilding

```
ai-2 doc index --in ai2-help-es-r1 --embedder nomic-embed-text-v2-moe pages/*.txt topics/*.txt
ai-2 knowledge export ai2-help-es-r1 --manifest manifest.yml -o ai2-help-es-r1.ai2pack
```

When `ai2-help` gets a new revision, translate what changed and rebuild both from the same manual.

## Measured

Revision 1 (2026-12-28): 32 documents, 248 parts, built on a 2011 laptop with ai-2 0.42.1 and llama.cpp b13368 in 44 minutes. A first build of the same day was replaced before it was published, after a content review: AI-2 shows the lines of one paragraph as running text, so commands and configuration lines that followed each other were joined into one line that could not be copied. The step-by-step examples now separate commands and configuration lines into individual paragraphs, each with its explanation in the sentence before it. The reference tables of commands still show as one paragraph per table. The same review added the note on choosing a key of one's own before the commands for another computer, the package check that also works on a Spanish system, and what to do when the Wi-Fi network stays on or the computer does not return to its own. The English `ai2-help` revision 5 still has the joined lines.

The questions are the ones `ai2-help` revision 5 was measured with, put into Spanish for this measurement, so they are not an outside set written by Spanish speakers. "Accepted document" means a document written down beforehand as holding the answer; the columns say where it stands among the documents of this Knowledge Pack. The chat was replayed with this Knowledge Pack beside the three that come with AI-2.

| Questions in Spanish | Accepted document first | In the first three | The chat shows a passage |
|---|---|---|---|
| The outside set of 20 | 16 | 18 | 6 |
| 17 ways of asking how to connect to Wi-Fi | 17 | 17 | 11 |
| 8 questions about reading on a phone | 8 | 8 | 4 |
| Wi-Fi connected with no internet, updating the system, no wireless networks shown | 3 | 3 | 2 |

None of the Wi-Fi questions shows the instructions for starting a Wi-Fi network: where the chat shows no passage, it offers the topic on connecting or asks the model. The chat shows a passage less often than for the English questions, because it shows one only when the passage stands clearly above the rest.

A known miss, kept as a case for a later revision: "Me pide la clave del wifi, ¿dónde la pongo?" finds the topic on reading on a phone first and the topic on connecting second. The chat shows no passage for it.

With this Knowledge Pack installed, the same 40 of the 538 test questions (389 English, 142 Spanish, 7 German) get a passage as without it. The chat's response changes for 54 of them: for 48, questions in Spanish about subjects of other Spanish Knowledge Packs now get the suggestion to install that Knowledge Pack, which the chat makes only for a search model already in use on the computer. Of the other six, two lose a second passage, one topic choice goes from two topics to one, "how do I update the system" shows the Spanish topic after the English one, one first aid question is offered two Knowledge Packs to look in where it was offered three, and for "do I need a lawyer to write a will" a health warning that did not belong there is gone, so the question goes to the model straight away where the chat waited for a click before.

## Reviewing

Anyone who knows the subject, or Spanish, is welcome to check these documents. [REVIEWING.md](../../REVIEWING.md) says what to look for and how to report it.
