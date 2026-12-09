# ai2-help

AI-2's own documentation as a knowledge pack, so a machine with no working network can still answer "how do I get the WiFi working?".

## What goes in

- the wiki pages, as published (`manual/*.md` in the ai-2 repository, which the public wiki is a copy of)
- the project README
- the task topics in `topics/`, which cover what the wiki states only as a row in a command table

That last part is the lesson from the first measurement. Two questions, "how can I make AI-2 use a stronger computer on my home network?" and "how do I stop the AI when I want the memory back?", both failed against the wiki alone: the answers existed only as table rows, and a row inside a 110-word part does not stand out to a question asked in plain words. Written as topics, both are found first.

Three topics cover routes with no internet: how to ask for one, how to get the map of a region and see which maps are installed, and what to do when a route cannot be worked out. They were written after "What routes are available?" in AI-2 Chat found nothing in this Knowledge Pack and was answered from the model's memory, wrongly. Revision 3 carries them.

## Rebuilding

Convert the wiki pages and the README to plain text (the markup goes, the words stay) with `pages.py`, from a checkout of the ai-2 repository at the release the pack is built for. It leaves out the README's last section, About. Then:

```
python3 pages.py /path/to/ai-2 pages/
ai-2 doc index --in ai2-help-r3 --embedder nomic-embed-text-v1.5 pages/*.txt topics/*.txt
ai-2 knowledge export ai2-help-r3 --manifest manifest.yml -o ai2-help-r3.ai2pack
```

The collection is indexed under another name than `ai2-help`, because a computer with AI-2 has this Knowledge Pack installed as a package and `ai-2 doc index` does not write into a packaged one. The id in the exported file comes from the manifest.

## Measured

Revision 3 (2026-12-09): 22 documents, 203 parts, built on a 2011 laptop with ai-2 0.36.0 from the manual as it stood for ai-2 0.37.0.

An outside question set of 20, counting a question as found when a document that holds its answer is among the results: first for 13, among the first three for 18. Revision 2, asked the same questions on the same computer the same day and counted the same way: 14 and 18. The three questions revision 3 does not find among the first three are whether the local AI works when the internet goes down, how to download another model, where its first three results name the setup's download but not the command, and whether GPU acceleration can be added later. They are candidates for topics of their own.

Eight questions about routes, written with the topics and so not an outside set ("What routes are available?", "how do I get directions without internet", "where is the route saved" and others): a routes topic or the Offline Routes page is first for 7 and among the first three for all 8.

Revision 2 was published with "top-1 18/20, top-3 20/20". The list of which document counted for each question was not kept, so that figure cannot be compared with the ones above.

## Reviewing

Anyone who knows the subject is welcome to check these topics. [REVIEWING.md](../../REVIEWING.md) says what to look for and how to report it.
