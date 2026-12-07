# Giving back to Wikimedia with your own account

What Research Desk gives back to Wikidata (and, later, Wikisource) is sent under the account of
the person who sends it. Wikimedia credits edits to who made them and does not allow shared
accounts for people, so each contributor connects their own account, once.

## Connect your account

Research Desk → **My Wikimedia Account**. The page lists the steps:

1. Open the registration page (the link on that page) while logged in to Wikimedia.
2. Propose an **OAuth 2.0** consumer and tick *This consumer is for use only by* your own
   username. An owner-only consumer needs no approval.
3. Grant *Edit existing pages* and *Create, edit, and move pages*, and, to send photographs or scanned
   books to Commons, *Upload new files*.
4. Submit, copy the **access token** Wikimedia shows, and paste it under **Connect**.

Research Desk asks Wikimedia who the token belongs to and whether it may edit, then keeps it
encrypted. Only you can read or use it; administrators cannot. **Disconnect** forgets it here
(revoke the consumer on Wikimedia as well if you want it dead everywhere).

## Send as yourself

Authorities → Give back shows **Send as {your username}** once you are connected: the names and
author links worked out from the library's matches are sent to Wikidata under your account.
Without a connection the page links here instead. A library's shared Push Target (a bot account)
still works for libraries that run one.

Wikimedia's own rules apply: edits can be reverted, the wiki's lag limits are respected, and
nothing is sent unless you press the button.

## Send your corrections back to Wikisource

A book that came from Wikisource has **Actions → Send to Wikisource**. It reads those pages as
they are on the wiki now and shows you, page by page, what would change, before anything is sent:

- a page **you proofread** here, which is not yet proofread there, goes back as *proofread*
  (level 3) with your corrected text, shown as a diff;
- a page **you validated** here, unchanged, which another person proofread there, goes back as
  *validated* (level 4), text untouched. Wikisource wants a different validator than the
  proofreader, so a page you proofread there yourself is left for someone else.

- on request (**Also add this book's text to pages that are empty or missing on Wikisource**), the
  book's text for a page that is **blank** or **does not exist** there: the page is created or filled
  as *not proofread* (level 1), the way OCR text is usually added for volunteers to proofread, or as
  *proofread* (level 3) when you proofread it here yourself. A page that already has text there is
  never touched this way.

Only your own work is ever sent, under your own account. Never sent: a page already validated
there; a page proofread there that you changed (what is on the wiki is not overwritten from here:
correct it there); a page whose wikitext has templates, links or notes into which your corrections cannot be fitted safely (see below);
a page that does not exist on the wiki, unless you asked to add the book's text (above). Each edit names the
revision you reviewed, so a page someone changed meanwhile is refused by the wiki itself and
reported, not overwritten. At most 25 pages go at a time, one by one.

**A whole book at once.** The dialog lists the first 25 pages, and **Send all N in the background**
sends every page it found (up to 1,000), after you confirm. The pages go one at a time with a pause, each
checked against the page as just read, so a page that changed on Wikisource meanwhile is refused by the
wiki and reported, never overwritten. It carries on if you close the window; a progress window shows how
far it is and has **Stop after this page** (pages already sent stay sent), and you get a Desk alert when it
ends. One book is sent at a time. Afterwards, refresh the book to see its new progress.

**Pages with formatting.** A page with templates, notes or other formatting is not flattened to plain
text. Your corrections are fitted into its wikitext, and only when every changed line is a line of
the page's text that appears exactly once there: the templates, notes and layout stay as they were,
and the result must read exactly as your corrected text or the page is left alone, with the reason
shown. Adding, removing or splitting lines on such a page, or a correction that spans a template, is
not fitted in: correct that page on Wikisource.

**The licence.** Wikisource's text is CC BY-SA 4.0. Sending needs the library's *Ground truth
licence* (Settings) to be CC0, CC-BY or CC-BY-SA, so what goes back is text the library is free to
share on those terms. Until it is chosen the button explains what to do.

After sending, *Refresh from Source* on the book reads the pages again so this library shows the
wiki's new level.

## Start a book on Wikisource

A book whose PDF this library holds has **Actions → Start on Wikisource**. It gives the scan to
Commons and makes the book's **Index page** on the Wikisource you choose (`kn.wikisource.org` for
Kannada), so volunteers can proofread it there. Before anything is sent the dialog shows:

- the file name on Commons (the Index page takes the same name), the description page exactly as
  Commons will get it, and the Index page with the book's title, author, language, publisher,
  place and year;
- what stops it, said plainly: a name already taken, the same file already on Commons, a Commons
  category that does not exist, or a Wikisource with no Index template.

You confirm the scan is the library's to give, or its owner agreed, under its licence, and that it
cannot be taken back. The book needs an open licence Commons accepts (CC0, CC BY, CC BY-SA or public
domain), a named author, and to be open to read here and not classified. The upload is under your
own account, in pieces for a large PDF, and is refused, never forced, on any warning from Commons.

Afterwards the book records its Commons file and its Index page. Use **Actions → Send to
Wikisource** to add the book's text (from OCR) to the new pages as *not proofread*
([Complete a book](wikisource.md#complete-a-book-then-give-it-back)). If the scan reached Commons but
the Index page could not be made, the dialog says so, and the Index page can be made on the wiki
from the file's page. Nothing here is tested against a particular Wikisource's own rules for books:
volunteers there may rename, merge or ask for changes to the Index page.

## Giving photographs to Wikimedia Commons

A photograph item (see [Photographs](photographs.md)) has **Actions → Send to Wikimedia Commons**.
It uploads the original file under your own account, with a description page and, when the photograph
names Wikidata items under *Depicts*, a structured-data *depicts* statement for each.

Nothing is sent before you have seen it. The dialog shows the file name Commons will give it (you
can change it), the description, the categories you choose, the licence, the author, what it
depicts, and the description page exactly as Commons will receive it. It checks with Commons as you
go: whether it already has the same file (by checksum), whether the name is taken, and whether each
category exists. You then confirm that the photograph is yours to give, or that its owner agreed,
under that licence, and that publishing on Commons cannot be taken back.

What stops it, with the reason on screen:

- **A licence Commons does not take.** Only CC0, CC BY, CC BY-SA and public-domain marks go; the
  photograph's *Licence URL* (Rights) says which. NC and ND licences are refused, as is no licence.
- **No author.** Commons credits the photographer: name them under Creators.
- **A photograph that is not open to read here**, or whose original is not held here.
- **A file over 100 MB**, or not a JPEG, PNG, TIFF or WebP.
- **A token that may not upload**: register the consumer again with *Upload new files* granted.
- **A duplicate, a name already taken, a category that does not exist.** Commons' own warnings are
  never overridden.

After sending, the item records the Commons file name, who sent it and when, and links to it; the
button goes away. One photograph is sent at a time, by a person who looked at it.
