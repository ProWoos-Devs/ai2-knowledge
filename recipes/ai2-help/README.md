# ai2-help

AI-2's own documentation as a knowledge pack, so a machine with no working network can still answer "how do I get the WiFi working?".

## What goes in

- the wiki pages, as published (`manual/*.md` in the ai-2 repository, which the public wiki is a copy of)
- the task topics in `topics/`, which cover what the wiki states only as a row in a command table

That last part is the lesson from the first measurement. Two questions, "how can I make AI-2 use a stronger computer on my home network?" and "how do I stop the AI when I want the memory back?", both failed against the wiki alone: the answers existed only as table rows, and a row inside a 110-word part does not stand out to a question asked in plain words. Written as topics, both are found first.

Three topics cover routes with no internet: how to ask for one, how to get the map of a region and see which maps are installed, and what to do when a route cannot be worked out. They were written after "What routes are available?" in AI-2 Chat found nothing in this Knowledge Pack and was answered from the model's memory, wrongly. Revision 3 carries them.

Revision 4 adds five topics for questions revision 3 did not answer well: using AI-2 with no internet, downloading another AI model, graphics cards and GPU acceleration, WiFi that does not work after installing, and having answers read aloud.

Revision 5 is built from the manual as it stands for ai-2 0.42.0, where the search is part of the Knowledge Packs window and the separate menu entry is gone, and adds six topics: reading Knowledge Packs on a phone, a tablet or another computer; who can see what when you share them; updating the system; connecting to Wi-Fi; WiFi that is connected with no internet; and a computer that does not see any wireless networks. The last four are short on purpose. The manual's new section on sharing where there is no Wi-Fi stood first for ordinary WiFi questions, and a short topic that says one thing is found ahead of a part cut from the middle of a long page.

The project README was part of the pack until revision 3 and is left out since revision 4. It says in short what the manual pages say in full, so its parts stood beside theirs in every search and the summary often came first.

## Rebuilding

Convert the wiki pages to plain text (the markup goes, the words stay) with `pages.py`, from a checkout of the ai-2 repository at the release the pack is built for. Then:

```
python3 pages.py /path/to/ai-2 pages/
ai-2 doc index --in ai2-help-r5 --embedder nomic-embed-text-v1.5 pages/*.txt topics/*.txt
ai-2 knowledge export ai2-help-r5 --manifest manifest.yml -o ai2-help-r5.ai2pack
```

The collection is indexed under another name than `ai2-help`, because a computer with AI-2 has this Knowledge Pack installed as a package and `ai-2 doc index` does not write into a packaged one. The id in the exported file comes from the manifest.

## Measured

Revision 5 (2026-12-28): 32 documents (16 manual pages, 16 topics), 221 parts, built on a 2011 laptop with ai-2 0.42.0 and llama.cpp b13368 from the manual as it stands for ai-2 0.42.0. Asked the same questions as revision 4 with the same script, the same day. "Accepted document" means a document written down beforehand as holding the answer; the columns say where it stands among the documents of AI-2 Help, not what the passage says.

| Questions | Revision 4 | Revision 5 |
|---|---|---|
| An outside set of 20: accepted document first | 17 | 18 |
| An outside set of 20: accepted document in the first three | 20 | 20 |
| 14 questions written for a test of the chat: accepted document first | 11 | 11 |
| 14 questions written for a test of the chat: in the first three | 14 | 13 |
| 8 questions about routes: accepted document first | 6 | 6 |
| 8 questions about routes: in the first three | 8 | 8 |
| 8 questions about reading on a phone, written with the topic: accepted document first | 4 | 7 |
| 8 questions about reading on a phone: in the first three | 5 | 8 |
| 8 questions about reading on a phone: the chat shows a passage | 2 | 6 |
| 17 ways of asking how to connect to Wi-Fi, from the audits: the topic on connecting first | 0 | 17 |
| 17 ways of asking how to connect to Wi-Fi: the chat shows that topic alone | 0 | 16 |
| Of 538 test questions on every subject, the chat shows a passage of the three Knowledge Packs | 40 | 40 |

Worse than revision 4 by that count: "can other programs use the AI through an API" no longer has the Local API Server page among the first three (it was third; the Home page is first in both), and "screen reader" finds the phone topic ahead of the Accessibility page. For the outside question on updating, the new topic Updating the system is counted as accepted.

The same 40 of the 538 get a passage and the same 498 do not, but what the chat does changed for eight of them, counting every topic and suggestion it lists. "How do I update the system" showed the Commands page and then a passage of Linux Essentials that starts in the middle of a sentence; it now shows the topic Updating the system alone. "Wifi is connected but no internet" showed The internet is not working from Linux Essentials; it now shows the short topic of AI-2 Help, which points there. "Why is wire coated in plastic" no longer gets the suggestion of Basic Physics for Children, "make a new folder for my homework" no longer gets a topic to choose, "copy files to a pendrive" is offered one topic where it was offered two, and "capital de Francia" is now offered the France topic. Two questions that get a list of Knowledge Packs to look in get a third one on it: "nothing works anymore, no tap water no toilet, where to begin" (Food Without Power) and "make a shopping list for a barbecue" (First Aid). Those six move because a passage's standing is measured against everything searched, and 30 more parts shift it.

Three earlier builds of revision 5 were not published. With the first, which added only the phone topic, "wifi is connected but no internet" showed the instructions for starting a Wi-Fi network, and "how do I update the system" showed only the passage that starts in the middle of a sentence. With the second, "how do I connect to wifi" and nine other ways of asking it showed those same instructions for starting a network; revision 4 showed no passage for it. With the third, which had a topic on connecting, "I need to use the school WiFi on my laptop" and "How do I choose a Wi-Fi network?" still did. The 17 questions were also used to choose the wording of the topic, so they check that the fault is gone and do not measure unseen questions. For "Where do I type the wifi password?" the chat shows no passage, though a search finds the topic first. The comparison now keeps the first passage and what the chat does for every question, not only whether a passage was shown.

Checked by the first passage: in a search, the question about the QR code and the question about stopping other devices both get the opening of the phone topic, which answers both. In the chat the QR question shows that passage, and the question about stopping offers the phone topic to open; "can people on my network see my own documents when I share" gets the topic on who can see what.

Revision 4 (2026-12-10): 26 documents (16 manual pages, 10 topics), 191 parts, built on a 2011 laptop with ai-2 0.37.0 and llama.cpp b12977 from the manual as it stood for ai-2 0.37.1.

Revisions 2, 3 and 4 were asked the same questions the same day with one script, which installs the file beside the other two Knowledge Packs that come with AI-2 and counts a question as found when a document that holds its answer is among the results. The list of accepted documents is written down with the questions (`questions.json` in the project's working files), and for revisions 2 and 3 it accepts the pages they have.

| Questions | Revision 2 | Revision 3 | Revision 4 |
|---|---|---|---|
| An outside set of 20: answer first | 13 | 13 | 17 |
| An outside set of 20: answer among the first three | 17 | 17 | 20 |
| 14 questions written for a test of the chat: answer first | 10 | 8 | 11 |
| 14 questions written for a test of the chat: among the first three | 14 | 13 | 14 |
| 8 questions about routes, written with the topics: answer first | 0 | 7 | 6 |
| 8 questions about routes: among the first three | 0 | 8 | 8 |
| Of 538 test questions on every subject, the chat shows a passage of the three Knowledge Packs | 41 | 38 | 40 |

Revision 3 was worse than revision 2 at putting the page with the answer first, which the first measurement of it did not show: the README, grown to 27 parts, came ahead of the pages it summarizes. Revision 4 leaves it out.

Three of the outside questions still find their answer second or third in revision 4: what this computer is capable of (the Home page comes first), whether a slow AI is normal for the hardware, and chatting without a web browser. Of the 538, three that revision 2 answered stay just under the chat's line with a larger AI-2 Help ("list of ai-2 commands" and two questions of Linux Essentials, at 0.442 to 0.445 against 0.45): a passage's standing is measured against everything searched, and more parts shift it by a few thousandths.

Revision 3 lost four placeholders written in angle brackets to the conversion ("ai-2 model pull ." for "ai-2 model pull <id>"); revision 4 has them.

Earlier figures: revision 2 was published with "top-1 18/20, top-3 20/20" for the outside set. The list of which document counted for each question was not kept, so that figure cannot be compared with the table.

## Reviewing

Anyone who knows the subject is welcome to check these topics. [REVIEWING.md](../../REVIEWING.md) says what to look for and how to report it.
