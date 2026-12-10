# Books from Wikisource

[Wikisource](https://wikisource.org) volunteers type in scanned books and proofread them page by
page. Research Desk can bring those books in: each becomes a book in the catalogue with its
**page text** (searchable inside the text, readable page by page beside the page image), its
details, and a link to its Index page and its scan on Wikisource. Wikisource keeps the scan and
the editing; the library keeps a searchable, citable copy of the text.

Works with any language's Wikisource: `kn.wikisource.org` (Kannada), `sa.wikisource.org`
(Sanskrit), `ta.`, `te.`, `ml.`, `hi.`, `bn.`, or the multilingual `wikisource.org`.

## Bringing a Wikisource's books in

Desk → Bringing In → Ingest Profiles → New, **Source: Wikisource**:

| Field | Meaning |
|---|---|
| **Wikisource Address** | `kn.wikisource.org`, for example |
| **Category of Index Pages** | a category whose Index pages are the books (`Category:Books`) |
| **Include Subcategories** | with a category, also take the Index pages of its subcategories, up to three levels down |
| **Index Pages** | Index pages to take, one per line (`Index:Name.pdf`; the `Index:` can be left out). Used with, or instead of, a category |
| **Every Index Page on This Wikisource** | tick to bring in every book on this Wikisource, for example all Kannada books on `kn.wikisource.org`; use *Max Items* to try a few first. A big Wikisource (English has tens of thousands) takes a long time and a lot of room: start small |
| **Read Only Books Changed Since the Last Run** | tick for a library that keeps a Wikisource in step: a later run asks Wikisource what changed since the last one and reads only those books, plus any new book. A first run, or a gap of over about three weeks (Wikisource keeps its list of recent changes for about a month), reads everything |
| **Pages to Take** | which pages' text comes in: *Any text* (every page that has text), *Proofread* (a person has checked it; the default) or *Validated* (checked by a second person too) |

**Check Wikisource** says how many Index pages it finds and shows the first book's details before
anything runs. **Run Ingest** then catalogues each book (an *Index page* is a book) and reads its
pages in the background, like any other run.

## What a book gets

- **Details** from its Index page: title, author(s), year, publisher, language, remarks. A book
  with no title there is named after its scan's file.
- **Page text** of the pages at the level you chose, from the transcription, as plain text
  (formatting templates are unwrapped, the others dropped, links give their words). The book's
  *Text source* says *Wikisource (proofread)* when every page taken was proofread, else *Wikisource*.
- **Printed page numbers**: from the Index page's page list (`<pagelist 1to10=roman 11=1 />`), so a
  page is cited as *p. iv* or *p. 12*, as printed, not as its scan number. Roman numbers (`roman`,
  `highroman`), a number to count on from (`11=1`) and words or a dash for a page or range (`1=Cover`,
  `2to3=–`) are read; without a page list the scan's page number is used.
- **Page images**: drawn by Wikisource from the scan (Wikimedia Commons), in *Page & text* and in
  the book's [IIIF manifest](iiif.md). The book's page links to its Index page and the scan.
- **Identifier**: `ws-<language>-<scan name>`, such as `ws-kn-Kanaka.pdf`.
- **Rights**: the text is CC BY-SA 4.0 (Wikisource contributors); the scan has its own rights, which
  its file page on Commons states. The book's record says both. Keep the licence if you share
  the text (exports, [ground truth](staff-guide.md#sharing-ground-truth)).

A run reads each book again (the wiki's pages are fetched in bulk); a book whose text and Index
page have not changed is left as it is. **Refresh** on a book (or *Refresh Items Already in
Catalogue* on the profile) reads it again regardless.

## Authors, linked to Wikidata

When a book's Index page links its author to a Wikisource *Author* page (`[[Author:Name|Name]]`) and
that page is linked to a Wikidata item, the author here is given that item as a **proposed** match
(*Desk → Catalogue → Authorities*), with the Author page named in its description. Nothing is confirmed
automatically: a person looks at it and confirms it or says there is no match. An author who already has
a Wikidata item, or was judged to have none, is left as they are. A book's own Wikidata item, where the
Index gives one, is kept with its Index details in the book's raw record.

## Keeping in step

With **Read Only Books Changed Since the Last Run** ticked, each run reads just the books whose Index
page or Pages were edited on Wikisource since the last run, and any book not yet here, so a whole
language can be kept current in minutes instead of a full re-read. The run's log says how many books
changed.

Anyone who proofread or validated a page here that someone *else* has since changed on Wikisource gets
a Desk alert naming the book and its pages, to refresh the book and look before sending theirs: a
page edited there since is never overwritten from here (Send to Wikisource names the revision it
reviewed, so the wiki itself refuses a stale edit). Their own edits there, from sending the page back,
do not raise the alert.

## Find the books that need proofreading

Take a whole language (**Every Index Page on This Wikisource**), then use the Items list in the Desk:
its menu has **Wikisource books to proofread**, which shows the books on Wikisource that are not fully
proofread, the least done first. Each book has *Wikisource Percent Proofread* and *Wikisource Pages
Still to Do* (columns to filter and sort by), kept from the last time it was read from Wikisource.

Then take the work from there: open a book, proofread its pages here
([Proofreading and re-OCR](staff-guide.md#proofreading-and-re-ocr)), and give them back with **Actions → Send to Wikisource**
([Wikimedia](wikimedia.md#send-your-corrections-back-to-wikisource)): pages you proofread go back as
*proofread*, pages you validated as *validated*, and pages that are still empty there can be filled from
the book's text. Refresh the book afterwards to see its new progress.

## Start a book here, then proofread it there

Books go the other way too. **Actions → Start on Wikisource** gives a book's scan to Wikimedia
Commons and makes its Index page, so Wikisource's volunteers can proofread it:
[Wikimedia](wikimedia.md#start-a-book-on-wikisource).

## How far a book is

Each page on Wikisource has a level: *without text*, *not proofread*, *problematic*, *proofread* or
*validated*. Whenever a book is read from Wikisource (a run, or **Refresh**) its pages' levels are
kept, whatever level you chose to take text at. The book's page on the portal says, for example,
*On Wikisource: 62% proofread (40 validated, 120 proofread, 30 still to check, 66 without text, of
256 pages)* with a link to help proofread it there. In the Desk the book's form shows the same as two
indicators at the top. The figures are as of the last read, so they move when you refresh the book
or the profile runs again (a book whose pages did not change is left as it is).

In **Send to Wikisource**, each page's name is a link to that page on Wikisource, to look at or edit
there, and on the portal a book from Wikisource has **Edit this page on Wikisource** beside its pages
in *Page & text*.

## Complete a book, then give it back

A book taken from Wikisource often has gaps: pages with no text there, or text nobody has checked.
Fill them here (read with OCR, then proofread in Research Desk), and send the result back with
**Actions → Send to Wikisource**: see [Wikimedia](wikimedia.md#send-your-corrections-back-to-wikisource).
Pages that are empty or missing there can be created or filled with the book's text as *not
proofread*, for volunteers to check, and pages you proofread go back as *proofread*.

## Good to know

- Pages that are not on Wikisource yet (not created, or blank) have no text here; the page image
  still shows. A book is catalogued with the number of pages its scan has.
- This is Wikisource's own transcription. Corrections made here (proofreading in Research Desk)
  stay here until someone sends them: **Actions → Send to Wikisource** shows what your own
  corrections would change, page by page, and sends the ones you approve under your own Wikimedia
  account ([Wikimedia](wikimedia.md#send-your-corrections-back-to-wikisource)). Re-reading a book
  from Wikisource does not undo a correction made here: corrected pages are laid over the source
  text, as for any book.
- Requests are polite: one at a time, with a pause, and a User-Agent that names Research Desk.
- Switched off with *Books from repositories* in [Settings → Features](staff-guide.md#features-and-your-institution).
