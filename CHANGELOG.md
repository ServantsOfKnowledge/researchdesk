# Changelog

## 0.158.0 (2026-12-10): The documentation names the right menus

- **Menu paths fixed.** The help pages said **Exchange → Connections**; the Desk's section is **Sharing**, so it is **Research Desk → Sharing →
  Connections**. Every other menu path in the documentation now names the section a screen is in (for example **Research Desk → Running the
  Library → Server**, **Research Desk → Portal → About Page**), and a test checks them against the Desk's sidebar so a renamed screen cannot leave
  a page pointing nowhere.
- **Wikisource and Wikimedia pages brought up to date** in the feature list, the roadmap and the technology page.

## 0.157.0 (2026-12-10): List or icon view on the home page

- **List or Icons.** The home page's results have a **List | Icons** switch: the list as before, or a grid of covers with title, author and
  year, two across on a phone. Kept per browser; searches inside the text stay a list.

## 0.156.0 (2026-12-07): Send a whole book to Wikisource at once

- **Send all in the background.** Send to Wikisource can send every page it found (up to 1,000), not just 25 at a time: after you confirm, the
  pages go one at a time under your own account, each checked against the page as just read, with a progress window, **Stop after this page**,
  and a Desk alert when it ends. It carries on if you close the window.

## 0.155.0 (2026-12-07): The language switch is back on phones

- **Language switch inside the phone menu.** 0.142 took it out of the phone's top bar to save room; it is now the last item in the folded
  menu, so a reader on a phone can change the portal's language again. Tablets and desktops keep it in the top bar.

## 0.154.0 (2026-12-05): Wikisource: printed page numbers, subcategories and a page link

- **Printed page numbers.** A Wikisource book's pages take their numbers from the Index page's page list (roman numerals, counting on from a
  number, a word or a dash), so citations say *p. iv* as printed.
- **Subcategories.** A category import can include its subcategories (**Include Subcategories**, up to three levels down).
- **Edit this page on Wikisource.** A book from Wikisource has a link to the open page on Wikisource in *Page & text*.

## 0.153.0 (2026-12-05): Wikisource authors linked to Wikidata

- **Authors get a proposed Wikidata match.** When a Wikisource book's Index links its author to a Wikisource Author page that is linked to
  Wikidata, the author here gets that item as a *proposed* match in Authorities, for a person to confirm. Nobody who already has a match is
  changed.

## 0.152.0 (2026-12-05): Corrections fitted into formatted Wikisource pages

- **Pages with templates and notes can be corrected from here.** Send to Wikisource used to skip any page whose wikitext had formatting that
  plain text would lose. Now your corrections are fitted into the page's wikitext, keeping its templates, notes and layout, when each changed
  line is found exactly once in it; the result must read exactly as your corrected text, or the page is skipped with a reason. Adding or
  removing lines on such a page is still left to Wikisource.

## 0.151.0 (2026-12-05): Keeping a Wikisource in step

- **Read only what changed.** An Ingest Profile for Wikisource can tick **Read Only Books Changed Since the Last Run**: a later run asks
  Wikisource for its recent changes and reads only the books whose Index or Pages changed, and any new book. A first run, or one after about
  three weeks, reads everything.
- **Proofreaders are told.** Someone who proofread or validated a page here gets a Desk alert when someone else changes that page on
  Wikisource, naming the book and the pages, so they refresh and look before sending.

## 0.150.0 (2026-12-05): Bring in a whole Wikisource, and find the books that need proofreading

- **A whole Wikisource in one profile.** An Ingest Profile for Wikisource can take **Every Index Page on This Wikisource** (every Kannada book on
  `kn.wikisource.org`, say) instead of a category or a list. *Max Items* tries a few first.
- **A worklist of books to proofread.** The Items list has **Wikisource books to proofread** in its menu: books on Wikisource that are not
  fully proofread, least done first. Books now carry *Wikisource Percent Proofread* and *Wikisource Pages Still to Do* to filter and sort by
  (filled when a book is read from Wikisource). From there: proofread here, then **Send to Wikisource**.

## 0.149.0 (2026-12-05): Start a book on Wikisource

- **Give a scan to Wikisource's volunteers.** **Actions → Start on Wikisource** on a book whose PDF the library holds uploads the PDF to
  Wikimedia Commons (in pieces, so a large book works) and makes its Index page on the Wikisource you choose, under your own Wikimedia account,
  after a review of exactly what goes and what stops it. The book then records its Commons file and Index page, and **Send to Wikisource**
  can add its OCR text to the new pages as *not proofread*. Needs a free licence, a named author, and an access token with *Upload new files*.
- **Send to Wikisource is available on any book that is on Wikisource**, not only those read from it.

## 0.148.0 (2026-12-05): How far a Wikisource book is

- **Per-page progress.** A book read from Wikisource now keeps every page's level there (without text, not proofread, problematic,
  proofread, validated), not only the pages it took text from. Its portal page says how much is proofread and validated and links to help
  proofread it; the Desk form shows the same as indicators. The figures update when the book is read again (a run, or **Refresh**); books
  already in the catalogue are read once more on their next run to fill them in.
- **Pages in Send to Wikisource link to Wikisource**, to look at or edit there.

## 0.147.0 (2026-12-05): Complete a Wikisource book, then give it back

- **Corrections can go back to Wikisource.** The *Books from Wikisource* page said they never do; it now points to **Send to Wikisource** (0.50).
- **Add the book's text to empty or missing Wikisource pages.** In **Send to Wikisource**, *Also add this book's text to pages that are empty
  or missing on Wikisource* lists the pages with no text there. Each is created or filled under your own Wikimedia account as *not proofread*
  (level 1), or *proofread* (level 3) when you proofread it here. A page that already has text there is never touched.

## 0.145.0 (2026-12-05): The phone search box: no typing helper, Search inside the box

- **Fix:** 0.143.0 meant to hide **Type in…** on a phone, but a later style put it back and it still squeezed the search box. It is now hidden
  on a phone for good (Ctrl+M on a keyboard still turns it on).
- **The Search icon sits inside the search box** on a phone, at its right end, instead of in a block beside it.

## 0.144.0 (2026-12-05): The accessibility page is brought up to date

- **Accessibility help matches what is built.** It now describes Easy reading, says that scans with no text are read with OCR as they come in
  (so only pages OCR reads badly are left to proofreading), says the typing helper is hidden on a phone, and lists the recent releases.

## 0.143.0 (2026-12-05): The phone's search box works again

- **Search is an icon on a phone.** The **Search** button is a magnifying glass there (its name is still read out), so the box has the room.
- **No "Type in…" helper on a phone.** It squeezed the search box to a sliver; it stays on a keyboard, where Ctrl+M turns it on.

## 0.142.0 (2026-12-05): A tighter home page on a phone

- **Search on fewer lines.** On a phone the search box and **Search** button share a row; *Match* and *Search in* sit side by side with their
  labels above; the "Type in…" helper shows only its button until it is switched on; the book count that repeated the results line is hidden.
- **The language switch leaves the top bar on a phone.** It is still there on a tablet or desktop.
- **The top bar fits one row.** The portal name leaves the top bar on a phone (the logo stays, and the name is under it on the page), so the
  text-size and menu buttons no longer wrap onto a second row.

## 0.141.0 (2026-12-05): The logo beside the name

- **An ingest profile can be renamed.** Click its name at the top of the profile to rename it; runs, exports and books that use it follow the new name.
- **More room on the home page.** The library's logo sits beside its name instead of above it, on a phone and on a desktop, so the search
  and the books come higher up.

## 0.140.0 (2026-12-05): Search options on one line

- **Search options on one line.** *Match* and *Search in* sit beside *Books* and *Inside the text* under the search box, not on a line of their own.

## 0.139.0 (2026-12-05): A lighter home page

- **Links move to the menu.** *Browse collections*, *Browse the archives* and *Write to the library* leave the home page for a **Browse**
  drop-down in the top menu (added once on upgrade, only for what the library has; staff can edit it in Website Settings).
- **The About me card is gone from the home page.** *About me* stays in the account menu.
- **The Servants of Knowledge note fills the About page.** It is a full-width card with its text in two columns (one on a phone), not a half-width strip.

## 0.138.0 (2026-12-04): A tidier home page and About me form

- **The home page's links in one place.** *Browse collections*, *Browse the archives* and *Write to the library* were three loose lines between
  the search and the results; they are now one row of buttons under the search box.
- **The About me prompt is a proper card.** The one-line "Tell us a little about you ×" note is a card at the top of the home page, with a
  clear **Tell us about you** button and **Not now**.
- **Write to the library is a form too.** The page is headed *Write to the library*, as its link says (it was *Contact us*). Name and email sit
  side by side above a larger message box in one card, with *optional* and *required* in words, and the privacy note and **Send** below.
- **The About me form is laid out as a form.** Each part is a card, the questions sit above full-width fields (country and website side by
  side), the contributors link is a hint under its checkbox, and **Save** stays in view at the foot.

## 0.137.0 (2026-12-04): Easy reading

- **A third way to read.** Beside the Book reader and Page & text, a new **Easy reading** tab shows one page of the book's text at a time,
  big and calm: Previous and Next, the arrow keys, a swipe or a slider to turn pages; size, serif or sans letters, Light, Sepia or Dark
  colours, line spacing and column width, kept on the device; the published Contents to jump by; Full screen that also keeps the screen
  awake. Paragraphs are rebuilt from the scan's line breaks.
- **Continue reading.** A book's page offers **Continue reading (page N)** when the reader has been there before, from Easy reading or
  Page & text. The place is kept in the browser, per device.
- Books set to Read only or Research only keep Page & text as their only reader, so they have no Easy reading tab.

## 0.136.0 (2026-11-26): The Servants of Knowledge note shows on the About page by default

- **On by default.** The About page's note about Servants of Knowledge (what the organisation does today) now shows unless a library unticks
  **Show a Note About Servants of Knowledge** on its About Page. An About page saved before the box existed gets it switched on once on
  upgrade; a library that has already ticked or unticked the box keeps its choice.

## 0.135.0 (2026-11-26): A note about Servants of Knowledge on the About page

- **About Servants of Knowledge.** The About page can end with a short section on who builds Research Desk and what the organisation does
  today: scanning with its own open-design scanners, the Repub and Research Desk tools from scanner to reader, its partner libraries, its
  approach to copyright and Creative Commons, and where the name and motto come from. Tick **Show a Note About Servants of Knowledge** on
  the About Page (Desk → Research Desk → About Page → More).

## 0.134.0 (2026-11-19): Sign up from the login page needs no email

- **Sign up goes to the password form.** Adding a social login put Frappe's own *Sign up* tab in front of readers; it emails a link to set a
  password, so with no mailbox working registration looked broken. On the login page, *Sign up* now goes to the library's one-page form
  (name, email and a password, signed in at once) whenever Reader Accounts lets people join, and keeps the page the reader came from.
  Social login buttons are unchanged.
- **Where email still matters.** Forgot password and links staff send still use email; the sign-in page of the docs now says how to test
  outgoing email and read the Email Queue when nothing arrives.

## 0.133.0 (2026-11-18): Use level for rules and profiles, and a name on restricted pages

- **Use level by rule and by profile.** *Settings → Access Rules* rows and *Ingest Profiles* now have **How It Can Be Used** (Full, Read only,
  Research only). New books take their profile's setting, else the first matching rule's (the rule that decides who can see a book decides
  this too), else Full. *Apply Access to Its Books* on a profile also sets the books it already has. For books already in the catalogue,
  filter the Items list (a collection, a language…) and use *Set How All Matching Books Can Be Used*.
- **A name on the pages (optional).** *Settings → Readers & Access → Name on Pages of Restricted Books* stamps the reader's name and the
  date faintly across every page image of a Read only or Research only book that this portal serves, so a screenshot can be traced.
  Pages kept on archive.org are not stamped.
- **Time-limited reading.** An approval to read already has an end date (and a default length in Settings), so a thesis can be read for a
  term and then lapse; nothing separate was added.

## 0.132.0 (2026-11-18): Read only and research only

- **How It Can Be Used.** A new setting on every book: *Full* (as before), *Read only* or *Research only*. Read only books are read page by
  page in the portal with no PDF, file, text or image download (no IIIF or OPDS file links either, and no archive.org reader or PDF frame).
  Research only is read only without the text: readers see page images and can search the text for hit pages and short snippets, but cannot
  see, copy, read aloud or download the page text.
- **Set in bulk.** Managers tick books (or filter) in the Items list → *Set How They Can Be Used*. Staff are not limited.
- **Works with approval.** A book can need approval to read *and* be read only. A screenshot cannot be prevented, and a book also open on
  archive.org stays open there; the docs say so.

## 0.131.0 (2026-11-18): Approval to read

- **A fourth visibility, Approval to read.** For restricted, lending-only, university or research books: anyone can find and cite the book,
  but only staff and readers a librarian has approved for *that book* can read it. It is set like the other levels (on a book, in bulk, by
  collection, ingest profile or access rule).
- **Ask, approve, decline.** A logged-in reader sees **Ask to read this book** with a box for why; staff get an alert and decide in the new
  **Access Requests** screen (tick several → Approve / Decline, an end date and a note to the reader). The reader sees the decision on the
  book's page. *Days an Approval Lasts* in Settings sets a default end; an expired approval stops by itself.
- **Fails closed.** Reading, page images, text, downloads, IIIF, OPDS, notes and search of the page text all check the approval; a book
  needing approval shows no words of its text in search results to a reader who is not approved. Read only and research only
  controls for these books follow in the next release.

## 0.130.0 (2026-11-17): The assistant reads a sentence as a search

- **Help Search.** With Settings → Assistant on, a search of four or more words with no filters may offer *Search Kuvempu with Kannada,
  1950–1959? Yes*: the sentence read as search words and filters. It keeps only words you typed, only languages and types the library has and
  real years, and applies nothing until pressed. The endpoint is public, so it is limited to 20 a minute per address and answers are kept an
  hour; with a hosted model the typed sentence is sent to it.

## 0.129.0 (2026-11-17): The assistant suggests subjects and a summary

- **Suggest Subjects and Summary.** With Settings → Assistant on, a book with no subjects or no description gets up to six suggested subjects,
  a two-sentence summary and a document type in its **Metadata Suggestions** draft (marked *Assistant*, with no page since they are not
  quotations). A person ticks Use This or Keep Current: subjects are added to the book's own, a summary fills only an empty description.

## 0.128.0 (2026-11-17): The assistant tidies contents

- **Tidy Contents.** With Settings → Assistant on, a table of contents the rules read unclearly (or could not find) is read by the language
  model from the contents pages, or the likeliest front pages. Its headings need a printed page and must start with words printed on those
  pages; it replaces the rules' list only when it found more, and the draft says *Read by the Assistant* for a person to check.

## 0.127.0 (2026-11-17): An optional small language model

- **Settings → Assistant.** An admin can connect a small language model, either a *Local server* (Ollama, llama.cpp, vLLM: nothing leaves
  your server) or a *Hosted API* (OpenAI-style address and key), and tick the uses wanted. It is off by default; *Actions → Test the Assistant*
  checks the connection. Hosted addresses must be public; a local server is the library's own machine.
- **It only suggests.** Every answer is checked against the page text (an ISBN needs its check digit, a year must be real, a value must be
  printed on the pages the model saw, so a guess is dropped) and lands in the usual draft for a person to use or keep.
- **First use: title-page details.** Where the rules find no publisher, place, year or ISBN, the model reads the first pages for just those;
  the draft marks each such detail *Assistant* in **Read By**. Contents, subjects and summary, and search help come next.

## 0.126.0 (2026-11-17): Details from the title pages

- **Read the title and imprint pages.** On a book (Items → book → Actions → Read Details From the Title Pages) Research Desk reads publisher,
  place of publication, year and ISBN from the first pages (English and Indian-language labels and digits). An ISBN needs a correct check
  digit; only details the book does not already have are offered. The result is a draft in the new **Metadata Suggestions** screen.
- **Check and apply.** Librarians and metadata managers see what the book has now beside what was read, the page image and the line it came
  from; they mend a value, choose Use This or Keep Current and Apply. The book keeps applied details through later ingests and they go out
  with its other metadata to the systems it is pushed to.
- **Many books at once.** Managers tick books in the Items list (or filter) → Read Details From the Title Pages. It runs in the background,
  changes no book, and alerts the person who ran it.

## 0.125.0 (2026-11-17): The table of contents of a book

- **Read the contents.** On a book (Items → book → Actions → Read the Contents) Research Desk finds the contents page among the first pages
  (headed *Contents*, *ವಿಷಯ ಸೂಚಿ*, *विषय सूची* and so on), reads its lines as heading and page (digits in any Indian script), joins wrapped
  headings and works out which page image each printed page is. The result is a draft in the new **Book Contents** screen.
- **Check and publish.** Librarians and metadata managers mend the headings, pages and levels and press Publish; only then do readers see
  **Contents** on the book's page, each heading linking to its page. Withdraw and Reject are there too. A list that reads unclearly is marked
  Needs a Look, and *Read the Contents Pages Again (OCR)* reads only those pages again with the OCR engine's Indian-language models.
- **Many books at once.** Managers tick books in the Items list (or filter and use the ⋯ menu) → Read the Contents. It runs in the background,
  skips books that have no page text or already have a list, publishes nothing, and alerts the person who ran it with the numbers.

## 0.124.0 (2026-11-17): Similar books

- **Similar books.** Every book page ends with books like it: more by the same author, the same series, similar subjects and similar titles,
  each book once and only those the reader could find by searching. Search results carry a *Similar books* link to it. The answer is kept an
  hour and nothing is shown when the book has nothing to compare.

## 0.123.0 (2026-11-17): More ways to sort, one collection filter, marked words in the book

- **Sort.** The Sort menu gains *Recently added* (when archive.org added the book) and *Author A–Z*, and the portal's Default Order can be
  either. The search engine needs both for every book, so the upgrade sends the book records again in the background (page text is not
  touched); until a book is sent, it comes last in these two orders.
- **One collection filter.** *Source collection* is left out of the filters when the portal has a collection for each archive.org
  collection (the default), because it listed the same names as *Collection*.
- **Marked words.** After a search inside a book, *Page & text* marks the words in the page's text, including the Indic spellings found for
  a word typed in Latin letters, and no longer marks OR or a word that was being left out.
- *Date archived*, *Date reviewed* and view counts, which archive.org also sorts by, are not stored here yet.

## 0.122.0 (2026-11-17): Only managers decide who can see a book

- **Visibility is a manager's decision.** The *Who can see it* field on a book, Mark Public, Set Who Can See Them and the bulk change by
  filter now need the ResDesk Manager, System Manager or super admin role. Cataloguers can still read the field, and still add books to
  collections. Readers could never change it. Books that come in through ingest profiles, access rules, deposits and the default keep
  getting their visibility as before.

## 0.121.0 (2026-11-17): Bulk changes to books live in the Desk

- **Off the home page.** The staff bar on the portal's search page (set who can see N matching books, add them to a collection) is gone,
  so the page is the same for everyone. It could only change everything a search matched, never chosen books.
- **In the Desk.** Items has them, with a checkbox on every row: tick any books → **Actions → Add to / Remove from Collection**, **Mark
  Public** (new, one step) or **Set Who Can See Them**. The menu (⋯) still does the same for every book matching the filters. With
  nothing ticked, the actions say so instead of failing.
## 0.120.0 (2026-11-05): Exact or similar search, and a field to search in

- **Match.** Under the search box, choose Similar words (as before), All the words, or Exact phrase. Exact phrase finds a sentence only
  where its words stand together in that order. It works for books and for text inside books.
- **Search in.** Look for the words only in a book's title, author, publisher, subject or description. Choosing Publisher lists a
  publisher's books.
- **Publisher filter.** Publisher joins Language, Decade and the others in the filters. The search engine builds the new filter when the
  site is upgraded; page text is not touched.
- The API's search takes `match` and `search_in`.

## 0.119.0 (2026-11-03): Search engine limits in Settings

- **Search engine limits from the Desk.** Settings → Machine Resources has three new boxes: Search Engine CPUs, Search Indexing Threads and
  Search Engine Priority (Low or Normal). Saving one asks the updater helper to set it and restart the search engine; without the helper the
  Desk shows the command to run. Until now these were set with `./resdesk.sh resources set` on the server.

## 0.118.0 (2026-11-03): The search engine yields to the portal

- **Lower priority for indexing.** Meilisearch now runs with a smaller CPU share than the web server and database (Docker: `cpu_shares` 256
  against 1024; native: `nice -n 10`). Indexing still uses every idle core, but when the portal or database needs the CPU it gets it first.
  `MEILI_CPU_SHARES` and `MEILI_NICE` change it. It takes effect when the stack is recreated (`./resdesk.sh resources apply`) or restarted.

## 0.117.0 (2026-11-02): One page-text sender, however long Pause All lasts

- **Page-text sender held once.** While Pause All was on, the page-text sender queued every ten minutes held itself each time, so the held
  list grew by six copies an hour and Resume released them all. A job with an id is now held once, and the ten-minute turn queues nothing
  while everything is paused.

## 0.116.0 (2026-11-02): Run History shows what each run did

- **Run History.** The list of ingest runs now shows when each run started, whether it was manual, scheduled or a sync, and how many books it
  added, updated and failed, so "how many new books came in, and when" is read straight off the list. It showed only the profile, the
  status and the totals before.

## 0.115.0 (2026-10-29): Quick starts for each job

- **Quick starts.** Five one-screen pages, each the first page of its track in the Desk's Help: running the library, cataloguing, the lending
  desk, looking after the installation and government records. Each lists a few steps, what to do every day and where the full page is.
  The long pages are unchanged apart from a line at the top pointing at the quick start.

## 0.114.0 (2026-10-29): Help that follows your role

- **Start here.** The Desk's Help opens on a page built from the roles you hold: the jobs they give you, a line about each and the page to
  begin with. The navigation lists only those pages, so a cataloguer no longer scrolls past the server, API and architecture pages.
  **Show all help** lists everything; a link into a page outside your roles still opens it. Nothing was removed or changed in the pages.

## 0.113.0 (2026-10-29): Install Notes screen for the registry

- **Install Notes.** On the site that is the registry (Settings → Install Note → This Site Is the Registry), a new screen under Running
  the Library shows how many installs have been heard from and are still sending, the counts by version, edition, install type and
  kind of institution, and the most recent installs, with a link to the full list. It is not listed anywhere else.

## 0.112.0 (2026-10-29): Logs have their own page

- **Logs are off the Server page.** Errors, Log QA, Failed jobs and Log files now have their own **Logs** page (sidebar → Running the
  Library, or *Logs* in the Server page's menu), so the Server page is only about updates, health, services, backups and resources.
  The per-service **Logs** button on the Server page's Services list stays, because it shows that one service's log live.

## 0.111.0 (2026-10-29): A tidier Desk sidebar

- **The Research Desk sidebar is regrouped.** Catalogue now holds only cataloguing; ingesting is under **Bringing In**, imports, exports,
  pushes and library systems under **Sharing**, lending under **Circulation** and buying under **Acquisitions**, and the portal's
  own pages (About, Site Pages, Translations, Reader Profiles, Portal Statistics) under **Portal**. **Running the Library** keeps
  Settings, People & Roles, Server, Background Jobs and Help. Nothing was removed or renamed, and the records-office screens
  of the governance edition still follow Server.

## 0.110.1 (2026-10-29): Install note test for the governance edition

- The install note's test now allows for the governance edition, which correctly never sends a note. 0.110.0 was not
  released only because of that test; this is the first release with the install note and Portal Statistics.

## 0.110.0 (2026-10-29): A faster dashboard, Portal Statistics on its own page

- **Page views are no longer counted on the dashboard.** Counting a big page-view log was what made it slow. Desk → **Portal
  Statistics** shows page views, visitors, the most-read books and views a day (7, 30 or 90 days), counted when it is opened and
  kept for ten minutes; the dashboard only links to it.
- The install note (0.109.0 and 0.109.1 were not released because their tests failed) is first released here, with its last test fix: a never-set "last sent" date reads as none.
- **The dashboard opens at once even with nothing counted yet** (after a restart): it says it is counting and fills in when
  the count is ready, instead of making the first visit wait.

## 0.109.1 (2026-10-29): Install note: fixes found by the tests

- The install note reads its settings straight from the database, so a change (the box ticked, the install ID just made)
  is never missed because of a cached value; its tests no longer leave an empty date behind. 0.109.0 was not released
  because of these; this is the first release with the install note.

## 0.109.0 (2026-10-29): The install note

- **The install note.** The installer asks whether this installation may tell Servants of Knowledge that it exists (offering yes;
  an unattended `--yes` install asks nothing and sends nothing), and
  if the answer is yes it sends a random ID, the version, the edition, how it was installed and the kinds of institution,
  about once a month. Nothing else, nothing from a Classified or governance site or an offline install, and nothing from an
  existing site until its Settings box is ticked. Settings → Install Note shows exactly what is sent and sends it now.
  [The install note](docs/install-count.md).
- **The registry.** research.servantsofknowledge.in can take the notes (Settings → This Site Is the Registry, off everywhere
  else): one record per ID, no address kept, only an exact note accepted.

## 0.108.0 (2026-10-29): Claims to vendors, bundled periodicals, self-service kiosk

- **Claims to vendors.** *Claim Letter* on a vendor lists the orders past their date and the periodical issues that are
  Late, as a letter to copy or print; *I Sent It* notes the date so nothing is claimed twice within two weeks. Managers get
  one Desk alert a night for orders past their date.
- **Several titles in one subscription.** A subscription can list more titles: each expected date has an issue for each,
  checked in under that title's own catalogue record.
- **Self-service kiosk.** A device with the new role ResDesk Kiosk opens `/library/kiosk`: a member scans their card, types
  the PIN they chose under My library, and borrows. Loans use the desk's rules; five wrong tries lock the card for fifteen
  minutes, and a kiosk that fails twenty times in ten minutes is refused; a session ends after a minute idle. A PIN is set with the account password. Returns stay at the desk.

## 0.107.0 (2026-10-29): Invoice lines and GST

- **Invoice lines.** An invoice can list what it bills (item, quantity, rate, HSN, GST %); each line's tax and the
  invoice total are worked out, and *Fill lines from the order* starts the list. An invoice without lines works as before.
- **GST.** Settings has the library's GSTIN and each vendor has theirs (checked for format and check character). The first
  two digits tell the state: tax is split into CGST and SGST within a state and IGST between states, and shown whole when
  either GSTIN is missing.
- **Checked against the order.** With lines the taxable value (the order's prices are before tax) is compared with the
  order and with what arrived, and a line that names an order line is checked on its own quantity.

## 0.106.2 (2026-10-29): Koha import of patrons and loans noted as on hold

- The roadmap now lists moving patrons, items, loans and fines from Koha as on hold, and why.

## 0.106.1 (2026-10-29): Install fix for 0.106.0; the overview picture and README show lending

- **Fixes the 0.106.0 install.** The periodical subscription screen had no code file, so a new site could not be installed and 0.106.0 was never released. A test now checks every screen has one.
- The "how it fits together" picture has a Lending and buying box, and the README names the lending desk.

## 0.106.0 (2026-10-29): Budgets, serials, interlibrary loan, online payment of fines

- **Budgets and invoices.** A budget has an amount; a purchase order charged to it refuses to go over what is left. Vendor invoices are checked against the order and what arrived (flagged when more than 5% over), approved and recorded as paid by managers, and turn a commitment into spending without counting it twice.
- **Periodicals.** Subscriptions with a frequency make the expected issues; checking one in makes a reference copy with a barcode; overdue issues become Late and managers get one Desk alert a night.
- **Interlibrary loan,** borrowing and lending, with fixed steps (a book cannot reach the member before it arrived). Members can ask for a book from My library; the other library's fee can be charged to them as a fine.
- **Online payment of fines through Razorpay payment links,** off until the library gives its keys. The card details go to Razorpay, no email or SMS is sent, the webhook is believed only with the right signature, and it is refused in Classified mode.
- *University or research institution* is now the name of the profile for universities and research institutions, in the installer and the docs.
## 0.105.1 (2026-10-29): Lending, finished

- **Fixed: receiving a purchase order failed** after a first refused attempt (the order stayed locked). Two deliveries entered together are still kept apart, with a database lock.
- **A way in to lending.** The library's home page now says *Become a member* (or *My library* for a member) when lending is on, and the installer offers the kind of institution *School or college library (lends books)* (`9`, or `school`).
## 0.105.0 (2026-10-29): Members, lending and acquisitions

- **New, off by default: the lending side of a library.** For a school, college or small library with no library system. Settings → Features → *Members, lending and acquisitions* (or the profile *School or college library (lends books)*) switches on **members** with categories and printable ID cards (a Code 39 barcode of the member number), **copies** with barcodes and labels, a **Circulation Desk** for lending, returning, renewing and marking lost with a barcode scanner, **holds** with a hold shelf, **fines**, and **acquisitions** (vendors and purchase orders that receive into copies).
- **Join the portal with an ID card.** `/library/membership`: the person gives the number on their ID card and their date of birth. On the library's roster with a matching date, they are a member at once; otherwise they wait for a manager, with a photo of the card if they sent one (an email alone never makes a member). The form answers the same either way, an ID number guessed at too often is closed for the hour, and the date of birth and the photo are deleted once a manager has decided.
- **My library** (`/library/loans`) shows a member's loans, due dates, renewals, holds, fines and ID card; a book's page shows the copies on the shelf and a hold button.
- No email is sent about loans. Returned loans with no unpaid fine are deleted after a number of days (180 by default), so no record of what people read is kept.
- Nothing is collected and no screen shows while the feature is off. A library that lends through Koha leaves it off.

## 0.104.2 (2026-10-27): Site Pages in the Desk menu after an upgrade

- **Fixed: the new Site Pages entry was missing from the Desk sidebar.** Frappe re-reads a shipped sidebar only when its date is newer than the site's copy, and ours never moved. The date now follows the release, so a changed menu reaches upgraded sites. Until then, `/app/rd-site-page` opens the list.

## 0.104.1 (2026-10-27): Read archive.org as a logged-in account

- **New: archive.org keys for ingest.** Settings → Internet Archive takes the account's access and secret keys (the ones the `ia` command-line tool keeps), or fetches them from an archive.org email and password with *Get Keys from archive.org Login* (the password is not kept). Ingest then sends them with every request, to archive.org hosts only, so it still works when archive.org refuses anonymous visitors. The keys go only over https. The login button is refused in Classified mode and never follows a redirect with the password. With no keys, nothing changes.

## 0.104.0 (2026-10-27): Pages of your own

- **New: Site Pages.** An organisation can write pages of its own in the Desk (about us, a programme, how to take part) and the portal serves them at `/p/<address>`, so it can be the organisation's website as well as its library. Each page can be a draft, limited to signed-in readers, linked from the top bar with its own label, and given a description for search engines. Published pages are in the sitemap. The text is cleaned of scripts.
## 0.103.3 (2026-10-26): Run a waiting job first

- **New: *Run first* on Background Jobs.** A waiting job can be moved to the front of its queue, so a small task no longer waits behind a long page-text or page-order job. A job already running is untouched; stop it if every worker is busy.

## 0.103.2 (2026-10-23): Readers land on the library, not the Desk

- **Fixed: "Not Permitted" right after creating an account or setting a password.** Frappe sent every new account to the Research Desk screen, which a reader (a website user, with only the Reader role) may not open. The Desk entry is now offered only to people who work in the Desk, so readers go to the library's main page. Sign-up under *Anyone can sign up* still gives the Reader role and nothing else.

## 0.103.1 (2026-10-23): After joining, the main page

- **Fixed: a "Not Permitted" page after creating an account.** Someone joining from a members-only book under *Sign up, admin approves* was sent back to that book, which they may not open until approved. They now land on the library's main page, where a note says the account is waiting for approval. A reader who may read still returns to the book they came from (only ever a plain path on this site), and with no book in mind goes to the main page.

## 0.103.0 (2026-10-23): Create an account on one short page

- **Sign-up no longer waits on email.** *Create an account* (`/library/join`; linked from the home page and from a book that asks you to log in) asks for a name, an email and a password, and signs the reader in at once. Before, Frappe's own sign-up sent an email whose link set the password, so a reader whose email was late, in spam or mistyped could not get in at all. The library's choice still holds: *Anyone can sign up* gives the Reader role, *Sign up, admin approves* files a Reader Request and leaves the person as a visitor until approved, and *Admins add readers* has no page. The login page's own *Sign up* still works.
- **Looked after.** Limited per visitor and per hour, a hidden field for robots, any password rules set in System Settings, a stop when far too many join in an hour, JSON-only so another site cannot sign a visitor in to an account it made, and a *go to* address that can only be a plain path on this site. The email address is not verified, so Reader Requests say to check it before approving. Forgot password still uses email.
- Help: *Creating an account* (readers), *Reader accounts* (Who can see what) and *Sign-in email and sign-ups* updated; the API page lists `sok_resdesk.signup.join`.

## 0.102.1 (2026-10-23): The Telegram card opens Settings at the Telegram fields

- **Connections → Telegram alert → Set up and test** opened Settings on its first tab. It now opens the form at the *Telegram Chat ID* field (the token field sits just above it), on the right tab and scrolled into view. The same works for any card whose button names a field.

## 0.102.0 (2026-10-23): A quicker Research Desk page, and Telegram's Chat ID found for you

- **The Research Desk page opens at once.** Its numbers used to be counted when you opened the page (kept five minutes), so a big catalogue made the first visit after each pause slow. They are now counted in the background, every hour and again when the last count is over five minutes old, and the page shows the latest count immediately. `./resdesk.sh bench execute sok_resdesk.dashboard.timings` prints which count is slow, if any still is. A book made *Cleared only* is left out of the counts at the next count, within the hour.
- **Find the Telegram Chat ID.** Settings → *Messages → Find the Telegram Chat ID* asks Telegram which chats have written to the bot and fills the Chat ID in, so no one has to read `api.telegram.org/bot…/getUpdates` in a browser (where a mistyped token gives `404 Not Found`). The Staff guide says what that 404 means. It fills the id in only when exactly one chat is found (anyone can write to a public bot); with several it lists them and you type yours.

## 0.101.0 (2026-10-22): Message us on Telegram

- **A *Message us on Telegram* button** on the Contact us page, when Settings → *Messages from Visitors* has a public Telegram username (the library's own account, a channel or a group: a username, never a phone number). `@name` and `t.me/name` are accepted and saved plain; anything else is refused. Not shown in Classified mode. Chats started there live in Telegram, not in the Desk's Messages.
- Help: *A "Message us on Telegram" button* in the Staff guide; the Technology map, Governance page, reader guide and feature list say the same.

## 0.100.0 (2026-10-22): Telegram as a connection you can test

- **Send a Test Telegram Message.** Settings → *Messages* sends one message to the saved chat, and says in plain words what to fix if it is refused: a wrong token, a chat the bot cannot write to, a server that cannot reach Telegram. The token never appears in the answer, the logs or the Error Log.
- **Connections.** Two new cards under *People and sign-in*: **Messages from visitors** (how many are new) and **Telegram alert** (set up or not).
- **Documentation.** *The Telegram alert* in the Staff guide: creating the bot, finding the chat ID, the test and its messages, and what Telegram does and does not receive; Connections, the Technology map (the Telegram Bot API) and the API page are updated, and the Governance page says the alert is off in Classified mode.

## 0.99.2 (2026-10-22): The home page works again for guests

- **Fixed (0.99.0 and 0.99.1): the home page and search answered "500" to signed-out visitors.** The new *Write to the library* link asked whether the library requires sign-in with a name that does not exist in that module. Signed-in people were not affected, which is why the tests did not see it; there is now a test as a guest.

## 0.99.1 (2026-10-22): The Telegram test sets its token the Frappe way

- The integration test for the Telegram alert stored the bot token with a method Settings does not have. It now uses Frappe's own password storage. No change to the feature.

## 0.99.0 (2026-10-22): Messages from visitors

- **Contact us.** A public page, `/library/contact` (linked from the home page), where anyone can write to the library; name and email are optional. Messages arrive in the Desk under **Messages** with a status (New, Read, Replied, Done, Spam) and a note for staff, and managers get an alert in the Desk bell. Research Desk sends no email for them.
- **Optional Telegram alert.** Settings → *Messages from Visitors*: a bot token and a chat ID make Telegram tell you privately that a visitor wrote, with a link to the Desk; the message itself never goes to Telegram, and your own number is never used. Off in Classified mode.
- **Looked after.** Limited per visitor and per hour, a hidden field for robots, a pause if far too many arrive, messages deleted after the days set in Settings (365 by default), and the whole feature can be switched off.
- Looked after (review fixes): off in Classified mode, and for guests where the library requires sign-in; the flood pause ignores messages marked Spam; messages are deleted for good (no copy kept in Deleted Documents); the hidden field has an unusual name so autofill does not trigger it.
- Help: *Messages from visitors* in the Staff guide.

## 0.98.1 (2026-10-19): How to check an offline bundle

- **Installation** has a short section, *Checking a bundle before you rely on it*: the commands to make a bundle, look inside it, install from it with no network, and confirm that a damaged or wrong-machine bundle is refused.

## 0.98.0 (2026-10-19): The redaction dialog is tested in a browser

- **Browser test of "Cover parts of a page".** The Desk dialog's own script now runs in Chromium in CI (`sok_resdesk/tests/ui/ui_cover_dialog.py`): drawing a box with the pointer gives percentages of the page, a box cannot be added before the page is on the screen or when it leaves the page, and a late reply for an old page is ignored. It runs against a stand-in for the Desk, not a live one.

## 0.97.0 (2026-10-19): A rate limit that cannot get stuck

- **Fixed: an endpoint answering 429 for good.** Frappe's `rate_limit` can re-create a counter without an expiry when a request lands just as the old one expires; the count then only grows and the endpoint refuses everyone from that address. This is what blocked the updater helper (`agent_sync`). Research Desk now uses its own `sok_resdesk.ratelimit.rate_limit`, which counts first and sets the expiry whenever it is missing, and an upgrade removes counters already stuck.

## 0.96.0 (2026-10-19): An offline install bundle, a doctor for "429", a roadmap that says what waits

- **Offline install bundle.** `scripts/make-bundle.sh [--edition governance]` writes one archive with the checkout and every Docker image; on a machine with no internet, `tar -xf` it and run `./install.sh --offline`. The installer checks the checksums and the machine type, loads the images, takes the edition from the bundle, and skips what needs the internet (sample books, Let's Encrypt). See [Offline install bundle](docs/installation.md#offline-install-bundle).
- **Updater helper and "429".** When the site answers the helper with 429 (too many requests), the doctor now says so, shows a site-wide `rate_limit` if the site configuration has one, and otherwise points at what is in front of the site; the helper waits a minute instead of asking every five seconds.
- **Roadmap.** Brought up to date, with a new section, *On hold, and why*.
- **Help pages brought up to date** for the governance edition: Governance (edition, roles, Classified mode), Installation, Getting started, Development, Technology (the Kannada converter, poppler for redaction), Access, Staff guide, Architecture. The Governance Mode box in Settings is hidden where the governance app is not installed.
- **`CLAUDE.md` is no longer in the repository.** It stays on the maintainers' machines (it is in `.gitignore`); earlier releases still contain it.

## 0.95.0 (2026-10-18): The overview picture names the governance app

- A test that put back the quiet-hours settings is retried when MariaDB picks it as a deadlock victim (it failed twice in CI, only against the quiet-hours job).
- "How it fits together" now says *Governance app (optional)* and lists disclosure and redaction, as the architecture does.

## 0.94.0 (2026-10-18): Photographs and recordings in a disclosure package

- A photograph, a recording or a bundle of leaf images that is *disclosed* now goes into the package with its files as they are kept (before, only its description was in the reply). Covering parts of such a record is refused with a clear message: disclose it whole or withhold it.
- The files of such a record are part of what is decided: if they change after the decision, it must be decided again. Only files in the record's own folder are taken.
- The roadmap is brought up to date.

## 0.93.0 (2026-10-18): Draw the covered parts on the page

- **Redaction by drawing.** On a disclosure request, *Cover Parts of a Page* shows the page and a records officer draws the boxes with the mouse or a finger, or types left, top, width and height; the boxes go into the *Covered Parts* table as before.
- **Only for those cleared.** Showing a page for drawing, and the preview, now refuse an officer who is not cleared for that record. (Before, the preview of a record classified after the request was made showed its page. The Administrator holds no clearance by role, so draws and previews only what a clearance lets them.)
- **The page on the screen is the page that is covered.** A box is added only while the page named in the dialog is the one shown; a page that fails to load shows nothing.
- **README pictures.** The front page shows the "How it fits together" picture again, with a portal and a Desk screenshot and the governance picture folded away.
- **Not yet:** a record that is not a PDF is still described in the reply, not included in the package.

## 0.92.0 (2026-10-18): A short README, and the long list in its own page

- **README.** The front page is now about 60 lines: what it is, how to install it, where the documentation is. Nothing was dropped. The full list of what Research Desk does is a new page, [What Research Desk does](docs/features.md) (also in the in-app Help); "How it fits together", with its picture, is in [Architecture](docs/architecture.md); the install, ingest, upgrade and updater commands were already in Installation, Getting started and Ingesting.
- **Architecture** says that the records-office doctypes, code and hooks are a second app, and how core reaches it.

## 0.91.0 (2026-10-18): Core no longer names the records office

- **Out of core.** The Security Officer and Records Officer roles, the records-office entries of the Desk menu and their Help buttons now come from the governance app; a standard install creates and shows none of them. (The Records Officer role still appears in the role list of a standard site, unused, because the Collection form lists it as a reader.) Core asks through two hooks (`resdesk_roles`, `resdesk_screen_help`).
- **For an auditor.** `python3 scripts/review_scope.py` counts the code of each edition.
- **Same for the governance edition.** The menu entries are added when the Desk loads, only for people who may open the screens.
- **Not yet verified on a live Desk.** The menu entries are added to Frappe's sidebar data as it loads; this is tested on sample data here, and CI cannot open the Desk, so look at the Research Desk menu after updating a governance install.

## 0.90.0 (2026-10-18): The records-office features live in their own app

- **Moved.** Classification and clearances, the audit log, retention and legal holds, the file register, directory sign-in, disclosure requests and redaction, Classified mode and the public-mirror endpoints (17 doctypes, their code, hooks and tests) are now in *Research Desk Governance* (`governance/`). A standard install has none of that code, tables or hooks to review. Research Desk reaches them only through its seams; a test fails if core imports the app.
- **Nothing to migrate.** No existing install used these features. On update, a standard site drops the empty tables; if any held records it leaves them and says so. A site that already has the governance app keeps its tables.
- **`--classified`** installs the governance edition, since Classified mode belongs to it.
- **Public mirrors.** A mirror site must have the governance app too: the main system now calls `sok_resdesk_governance.mirror.*`.
- **Still listed in core:** the help page and a few menu names; they go in 0.91. The search index is told of a deletion only once it has gone through, so a book under a legal hold stays findable.

## 0.89.0 (2026-10-18): A second app for the records office, installed only when asked for

- **Editions.** `./install.sh --edition governance` (or `RESDESK_EDITION=governance` in `.env`) installs *Research Desk Governance*, a second app in the `governance/` folder, next to Research Desk, on Docker (built into the image) and native installs, in new installs and in `./upgrade.sh`. The standard edition is the default and is exactly as before. See [Editions](docs/installation.md#editions).
- **No change for you yet.** The second app is empty; the governance features move into it in 0.90. An existing install stays standard. CI now also installs the governance edition and runs Research Desk's tests with both apps present.

## 0.88.0 (2026-10-18): The updater helper looks after its own token, and a doctor says why it is not working

- **If the Server page says the updater helper is off (or not reporting) and restarting the stack changes nothing**, the usual cause is that the helper's token, kept in `.env` and in the site configuration, differs between the two (a restored backup or a re-created site loses the second). Now the helper puts the token from `.env` back when the site refuses it (at most every ten minutes, and it says so in its log), and on Docker installs starting the stack does the same (`create-site`; `docker compose restart` does not run it).
- **`./resdesk.sh updater doctor [--fix]`** says in plain words what is wrong, for a Docker, native or Coolify install: the values in `.env` (the token, `COMPOSE_PROFILES`, `RESDESK_DIR` after the folder was moved, `DOCKER_GID`), the helper's container or process, the token in the site configuration, and whether the helper can reach the site. `--fix` repairs what is safe; an upgrade runs the fixes that need no restart. The Server page now points to it. See [Server](docs/server.md#when-the-helper-stops-working).

## 0.87.0 (2026-10-18): Core no longer reaches into governance

- **No change for users.** Governance (the audit log, classification and clearances, Classified mode, retention, the file register, directory sign-in, disclosure) is being made separable, so a library that does not use it has none of it to review. The general code now asks for it only through `seams.py` and the hooks the governance layer lists in `hooks.py`; the clearance rules moved from `access.py` to their own module, `clearance.py`; and two new tests fail if any other module imports a governance module (`unit_boundaries.py`) or imports a name its module no longer has (`unit_imports.py`). With governance not installed, nothing is logged and a classified record stays hidden. See [Development](docs/development.md#the-governance-seam).

## 0.86.1 (2026-10-18): The disclosure test names the refusal it gets

- Test only: an officer who may not see a record is refused by the permission rule before the check on save; the test now accepts either.

## 0.86.0 (2026-10-18): Disclosure requests, and redaction that really removes

- **Disclosure requests** (Desk → Running the Library): a request to see records, with the day the reply is owed (new setting *Days to Reply to a Disclosure Request*), a decision for each record (disclose, disclose redacted, or withhold, with the ground relied on) and a records officer's *Decide*. A request is seen only by someone who may see every record it lists, and is never deleted.
- **Redaction**: boxes (in percent of the page) are burned into a picture of each page, so nothing under a box is left in the file; *Preview a Page* shows the result. *Make the Package* builds, in the background, a ZIP with the files, the redacted copies and a `reply.txt` listing each decision and ground (and the new *Appeal Note*), kept as a private file with its SHA-256 and in the audit log. A box on a page the record lacks is refused; a changed file or level after the decision stops the package; a withheld record is named by number only. See [Disclosure requests and redaction](docs/governance.md#disclosure-requests-and-redaction).

## 0.85.2 (2026-10-18): Classifying a record clears its review flags

- A record's open review questions no longer linger when it is classified; they were kept until the next nightly scan. The 0.85.1 test, which found this, passes only with the fix.

## 0.85.1 (2026-10-18): The classification-gap test scans the way the nightly scan does

- Test only: it passed the classified record to the scan by name; the nightly scan leaves such records out, and the test now checks that.

## 0.85.0 (2026-10-18): Classified records no longer leak through the Desk's counts and queues

- The workspace numbers, the cataloguer's review queue and its duplicate list now leave out records a person is not cleared for; a record cannot be classified below a file that holds it; the leaver check refuses to run on a broken LDAP setup. Still open, and said so in [Governance](docs/governance.md): archival units and deposits cannot be classified, and the Server page's page total counts classified pages.

## 0.84.0 (2026-10-18): Old Kannada font text, and a Keycloak page

- **Old Kannada font text to Unicode**, with the Sanchaya Kannada Font Converter (its engine is copied unmodified into `sok_resdesk/vendor/kannada_font_converter`, GPL-3.0-or-later, and run as a separate Node program; the rest stays MIT). New setting **Convert Old Kannada Fonts in PDF Text**: when a PDF's text layer is read, pages in Nudi, Baraha, ShreeLipi and twelve other old fonts are converted so the book can be searched; and a Desk screen **Convert Old Kannada Text** for one text at a time. Never stops an ingest. See [Old Kannada font text](docs/legacy-kannada.md).
- **Single sign-on with Keycloak**: a setup page for Keycloak as the library's sign-in, also in front of LDAP, Active Directory or a SAML identity provider. See [Single sign-on with Keycloak](docs/keycloak.md).

## 0.83.0 (2026-10-18): The file register

- **File register**: numbered files (the department's own number, or `F-year-number`) with a subject, level, department and place, the records in each, who has it, and every movement. Files follow the same need-to-know rules as records (hidden from people not cleared, never sent to one, never less restricted than the records in them); a file is sent, received, closed and reopened through checked steps, never by editing who holds it; every step is in the audit log; files are closed, not deleted. See [File register](docs/governance.md#file-register).

## 0.82.0 (2026-10-18): Directory sign-in: LDAP and single sign-on

- **Directory sign-in** through Frappe's LDAP Settings and Social Login Keys (OpenID Connect), with the rules a government installation needs: a directory cannot hand out the governance duties (system manager, super admin, security officer, records officer); LDAP must be encrypted with a checked certificate; providers use https and cannot take over accounts by email; clearances never come from a directory. Directory sign-ins are listed (Directory Sign-ins) and marked in the audit log, and a **nightly check switches off and signs out an LDAP account the directory no longer has** (two misses in a row; never the Administrator or the last system manager). A directory cannot sign in as an officer it did not create, and a night's check that would switch off more than a fifth of everyone, or finds an empty directory, changes nothing. The Server page shows the directory and warns when a setting breaks the rules. See [Directory sign-in](docs/governance.md#directory-sign-in).
## 0.81.1 (2026-10-18): Retention test uses a year an item accepts

- **Tests:** the retention test for a record not yet due used the year 2999, which a record refuses; it now uses this year.

## 0.81.0 (2026-10-18): Retention rules and legal holds

- **Retention rules** (how long records are kept, counted from the year of the record or the day added, for a department or collection; the longest period governs), a **daily list** of what is due, and **Disposals**: nothing is destroyed or transferred until a records officer approves the list, and each record is checked again first. **Legal holds** keep records out of every list and make them impossible to delete until released. New role **ResDesk Records Officer**; new Desk screens Retention Rules, Legal Holds and Disposals. See [Retention and legal holds](docs/governance.md#retention-and-legal-holds).

## 0.80.0 (2026-10-17): The public mirror

- **A public mirror**: a second, read-only Research Desk on another container or server, fed only by the main system. The new push target **Public mirror** sends a book (record, PDF, cover) only when it is published, Public, Open, the library's own, and unclassified, and takes it off the mirror within a minute of it being classified, unpublished, made less than public or deleted (and in an hourly pass). The mirror never connects to the main system; its token is `RESDESK_MIRROR_TOKEN` in `.env`, kept in the site configuration. It stays available in Classified mode. See [The public mirror](docs/governance.md#the-public-mirror).

## 0.79.0 (2026-10-17): Classified mode

- **Classified mode** for Secret and Top Secret records, chosen when installing (the new question, or `--classified`; `resdesk_classified` in the site configuration, which no Desk setting can change). It refuses every outside web request and outgoing mail connection except to the machine itself, the search engine and hosts named in `resdesk_allowed_hosts`; turns the updater helper off and sets archive.org, repository and Wikisource ingest schedules to Manual; keeps Governance Mode on, the portal behind sign-in and the features that talk outside off; keeps what readers searched for out of the audit log; and shows its state on the Server page. The firewall and disk encryption remain the deployment's. See [Classified mode](docs/governance.md#classified-mode).

## 0.78.3 (2026-10-17): Governance tests clean up after themselves

- **Tests:** the governance test that changes a clearance now deletes the old one properly (its department rows too), so the test, not the product, no longer sees a leftover department.

## 0.78.2 (2026-10-17): A revoked clearance stops at once

- **Governance Mode:** a person's clearance is read afresh on each request, not from a cached copy, so removing or lowering it takes effect immediately. Two of its tests are corrected.

## 0.78.1 (2026-10-17): Classification installs, and Governance Mode documented

- **Fix for 0.78.0, which did not install** (MariaDB: "Row size too large": the item's table is already full): a record's level and department are now a line in **Classified Records** (RD Item Scope), not columns on the item. Nothing else changes for the person using it.
- **Docs:** [Government and institutional use](docs/governance.md) is now the whole design (the decision on every request, how classification and clearance work, the audit log, where each surface enforces it, what is not covered, and how to deploy), with a diagram; the architecture guide, the development map, the roadmap and the README mention it, and the *How it fits together* picture shows Governance Mode and the Coolify route.

## 0.78.0 (2026-10-17): Classification and need-to-know

- **Governance Mode:** records have a **level** (Unclassified, Restricted, Confidential; Secret and Top Secret only on a Classified-mode installation) and an optional **department**. A classified or department-scoped record is hidden from everyone without a clearance for it: search, its page, its files (never cached), IIIF, OPDS, OAI-PMH, SRU, exports and pushes. Nobody has a clearance by role; only the built-in Administrator sees all, and that is audited.
- **Departments** (a tree: offices see the offices below them) and **Clearances** (a level and departments per person), kept by the new role **ResDesk Security Officer**. **Items → Actions → Set Classification** classifies many records; one record's level and department are a line in **Classified Records** (RD Item Scope), kept apart from the item because its table is already at MariaDB's row limit. Governance Mode cannot be switched off while classified records exist, and a classified record stays hidden even if it were (the hiding does not depend on the switch). Clearances can only be granted within the grantor's own level and departments, never to oneself; departments are kept by super admins.
- Not yet covered: archival units, deposits and readers' notes (a classified book's are hidden from everyone). See [Government and institutional use](docs/governance.md).

## 0.77.0 (2026-10-17): Governance Mode and a tamper-evident audit log

- **Governance Mode** (Settings → Government and institutional use, administrators only), off by default.
- **Audit log:** with it on, each book view, file download, search, change of who can see books, and sign-in or sign-out is written to a log that cannot be edited or deleted from the Desk or the portal. Each line is hashed (with a secret kept outside the database) with the one before it, written under a short lock that never holds up a reader; **Audit Log → Check the log** says where it was tampered with. See [Government and institutional use](docs/governance.md).

## 0.76.6 (2026-10-17): Documentation up to date

- **Docs:** the README status, the architecture note on the updater helper and Coolify, the Background Jobs table, the Server page's stuck-task button and the source-tree map now match 0.76.

## 0.76.5 (2026-10-17): Drag and drop files onto the deposit form

- **Deposit:** files can be dragged onto the Files box of the portal deposit form, as well as chosen with the button (which still works from the keyboard). Staff can deposit the same way.

## 0.76.4 (2026-10-17): Server tasks show on Background Jobs

- **Background Jobs:** a new card, *Server tasks (upgrades, restarts, backups)*, lists the latest five tasks asked for on the Server page with their status, so an upgrade in progress or one that is stuck can be seen next to the other jobs.

## 0.76.3 (2026-10-17): The page-text sender no longer trips on error 1020

- **Search queue:** the sender read each book, waited for the search engine (sometimes minutes), then wrote back from the same database snapshot, so any change to the book meanwhile made MariaDB refuse the write (error 1020) even after 0.65.1's retries. The snapshot is now released before the write, and a batch is tried five times instead of three.

## 0.76.2 (2026-10-17): A stuck server task can be cleared

- **Server page:** a task still shown as Running because the updater helper never reported its result (an upgrade that restarted it, say) now has a **Clear stuck task** button. It marks the task Failed so the next upgrade or restart is not blocked for the three hours it used to wait.

## 0.76.1 (2026-10-17): The Server page says what kind of setup this is

- **Server page:** the Install tile now says Native, Docker or Coolify, and the Updater helper tile and card say why the helper isn't used: on Coolify it can't run (and shows **Via Coolify** once the three `RESDESK_COOLIFY_*` variables are set, or which ones to set), instead of a bare "Off".

## 0.76.0 (2026-10-17): Restart and redeploy from the Server page under Coolify

- **Coolify:** the Server page can restart the whole resource and redeploy the latest code by asking Coolify's API, where the updater helper can't run. Set `RESDESK_COOLIFY_API`, `RESDESK_COOLIFY_TOKEN` (a token with the deploy permission) and `RESDESK_COOLIFY_APP` (the resource's uuid) in the resource's environment variables and redeploy once; see Installation → Coolify. Where the helper runs, nothing changes.

## 0.75.2 (2026-10-17): The default logo reaches the portal

- **Logo:** the Servants of Knowledge logo showed in the Desk but not on the portal: the portal's home page and top bar only read the Logo setting, which stayed empty on a site that did not get it at install. A library with no logo of its own now gets the default one set, on a new install and, by a patch, on a site that never set one, and the portal's home page falls back to it. A library that set its own logo keeps it.

## 0.75.1 (2026-10-17): Native installs: the updater helper starts again

- **Native installs:** `./resdesk.sh updater on` failed with `cd: scripts/..: No such file or directory`, so the updater helper never got into the Procfile. The Procfile script now works out the app's folder before it moves into the bench.

## 0.75.0 (2026-10-15): The Servants of Knowledge logo is the default

- **Logo:** a new install starts with the Servants of Knowledge logo as its Logo (Settings → Logo & Branding), so the portal, the browser tab, the Desk's app icon and the help pictures all carry it from the first day instead of a generic icon. Libraries that set their own logo keep it. The Desk's app icon and the apps screen use it when no logo is set. The first-steps list still asks for a logo until the library sets its own.

## 0.74.4 (2026-10-12): Audit fixes: failed emails sent again, lighter contributors list, safer folder source

- **Email:** the watchdog puts failed emails of the last twelve hours back in the queue (after half an hour, twenty per run), so a mail outage no longer leaves people without their link. Older ones stay failed: **Send a new link** is better than a stale one.
- **Contributors:** the list is kept for ten minutes and shows at most 500 people, so the page and the sitemap no longer query the database on every request.
- **Folder source over HTTP:** redirects (also on the existence and signature checks) are checked, so a folder host cannot send the server to a private address.
- **Checks:** a browser test covers the slow page image notice; the accessibility check's tolerance of a slow archive.org says when to revisit it.

## 0.74.3 (2026-10-12): Accessibility check tolerates a slow archive.org

- **Checks:** the CI accessibility check waited for the network to go idle on every page, and the book page (which embeds archive.org's reader) timed out when archive.org was slow. It now loads each page, waits up to eight seconds for the network to settle, and checks the page either way.

## 0.74.2 (2026-10-12): Slow page images are announced

- **Page & text:** when a page image takes more than five seconds to arrive from archive.org, the reader now says so and that the text is already there, instead of looking broken. The message goes when the image arrives or fails.

## 0.74.1 (2026-10-12): Accessibility check no longer waits for the network to go idle

- **Checks:** the CI accessibility check timed out loading the logged-in Page & text view, whose page images come from archive.org and keep the network busy. It now waits for the page to load and settle instead; no change to the library itself.

## 0.74.0 (2026-10-12): Contributors page, more self-healing, every public endpoint rate limited

- **Contributors:** people and organisations who ticked *The library may name me as a contributor* in About me are listed at `/library/contributors` (name, role, organisation, place, website, a few words). Their volunteering and support details are never shown. The About page links to it and the sitemap lists it once someone is named; a browser test checks it with axe-core.
- **Self-healing:** the watchdog also clears the lost record of any other Research Desk job (a fixity audit, a review scan, one book's re-OCR), seen dead twice, so the next run starts.
- **Email:** Frappe's own notifications (mentions, assignments, shares, energy points, event reminders) no longer email: their types are skipped, and every account's own email-notification setting is switched off now and for each new account (a person may turn it back on in their Notification Settings). Any Email Digest is paused.
- **Rate limits:** ten public endpoints had none (a book's details, the statistics, one note, an EAD finding aid, OAI-PMH, the annotation protocol, a ground-truth download, the language switch and the statistics config). They have now, and a test fails if a public endpoint has none.
- **Checks:** a weekly CI run compares the vendored jquery.ime with its latest release and opens one issue when it is behind; two read-only review subagents (security, documentation) are in `.claude/agents/`, and `/release` asks both before a push.

## 0.73.2 (2026-10-12): Audit fixes

- Choosing books by collection (bulk changes, and an OAI-PMH `set`) matched `%` and `_` as wildcards, so a collection name containing them could select other collections' books. They now match themselves.
- A second index on the three fields used to find books still to score, which the watchdog now asks about every ten minutes.
- Clearing a lost job's record now makes one pass over Redis instead of nine.
- A test (run in CI) that fails if a Frappe update renames the call used to send a fresh password link.
- The dates of earlier changelog entries are now each version's real release date (they had drifted ahead, to as late as 2026-11-07).

## 0.73.1 (2026-10-12): Email only for account messages

- Alerts (a part stopped, disk nearly full, a failed backup or upgrade, a new release) and deposit notices are no longer emailed to managers, reviewers or anyone else. They appear as Desk notifications, and alerts also go to the webhook if one is set. Email is used only for welcome and password-reset links, sign-up messages and the test message you ask for.
- The settings *Email Alerts to Managers* and *Also Email* are gone. Depositors see the decision and the reviewer's note on their Deposit page.
- A test fails if any new code sends email.

## 0.73.0 (2026-10-12): Mailed links that do not arrive expired; test accounts for every kind of person

- **Why links arrived expired:** Frappe lets a welcome or password-reset link live 20 minutes from the moment the email is made. Installing or upgrading now makes it 24 hours (unless an administrator had chosen a time), and the Server page has a new section, **Date, time and sign-in links**, with the time zone, the time now, the link life, and the emails waiting or failed. Administrators change the time zone and the link life there; managers can send any account a fresh link.
- `resdesk test-accounts` makes a test account for every kind of person (visitor-level, reader, depositor, proofreader, cataloguer, manager, super admin, System Manager, and a switched-off reader), on `@example.org` so no email can reach anyone, with one password shown once; `--remove` deletes them. New page: [Testing with test accounts](docs/test-accounts.md).

## 0.72.0 (2026-10-12): Self-healing for the jobs that carry on by themselves

- Every ten minutes a watchdog looks at the two jobs that queue themselves again (sending page text to the search engine, scoring OCR quality). When there is work waiting and the job's record in Redis is not held by a queue or a worker (the worker was restarted or killed), it clears the record and queues the job again, so the work no longer waits for someone to press *Send now* or *Score now*.
- It acts only after seeing the job dead on two checks in a row, never while background work is paused or stopped, and never starts a job that has no record. Background Jobs → Machine shows the latest repairs.

## 0.71.7 (2026-10-07): Outgoing email: "Connection unexpectedly closed" explained and prevented

- That error is the mail server hanging up because the security choice did not match the port (465 speaks SSL from the first byte; 587 starts plain and upgrades with STARTTLS). Choosing a port in the Outgoing email dialog now picks the matching security; saving corrects a mismatch and says so; and if the server hangs up anyway, the message says what to check in plain words.

## 0.71.6 (2026-10-07): Checks that run for you

- `CLAUDE.md` with the project's rules; a push guard and a format hook for Claude Code (`.claude/`); `/release` and `/docs-page` skills; `scripts/prepush.sh`; an optional pre-commit configuration.
- Browser tests (`sok_resdesk/tests/ui`, `scripts/ui-tests.sh`, a CI job): About me, typing in your own language and the proofreading language picker, in Chromium, with axe-core.

## 0.71.5 (2026-10-07): Background Jobs says what each worker is doing

- A line above the parts list on Background Jobs → Machine: how many workers are busy, what each is doing, for how long, and how many wait for work. One busy worker and seven waiting is normal while a single job (sending page text, scoring) runs; the docs say so.

## 0.71.4 (2026-10-07): Score now and Worst first work again

- **Score now** (Background Jobs → Machine → OCR quality) clears a scoring job that was on record but not running (left by a restart or a killed worker, which made every later press do nothing), then starts one. It says when nothing can start (Pause All, or everything was just stopped) and when there is nothing left to score.
- **Worst first** opens the books that have a score, lowest first (the address's `order_by` was not read by Frappe's list, so it showed them in the usual order).

## 0.71.3 (2026-10-07): Outgoing email: switching to Gmail no longer keeps Resend's login, and the dialog says what happened

- Choosing a provider now clears the login name unless the provider has its own (Resend's `resend` stayed in the box and made Gmail refuse the sign-in); the server also drops a leftover `resend` login for any other provider.
- The Outgoing email dialog shows *Saving…*, *Saved. Sending a test email…* and the reason for any failure inside the dialog (a failed test no longer looks like a failed save), and closes itself when the test works.

## 0.71.2 (2026-10-07): README: a new introduction, and "How it fits together" as a picture

- The README's introduction now describes what Research Desk has become: an open-source digital library, archive and research platform for institutions (also the app's description in Frappe).
- The README's text diagram is now a picture (an SVG drawn by `scripts/gen_overview.py`, with the Servants of Knowledge logo, readable in light and dark themes, with a text description for screen readers); the full text version stays underneath, folded.

## 0.71.1 (2026-10-07): Reader guide: pictures with test records and broken thumbnails taken out

- The portal home, search results and book page pictures in the reader guide were taken on a test library (broken cover images, "Test Author" records, an empty reader) and are removed until they can be retaken on a real library (roadmap).

## 0.71.0 (2026-10-07): Type in your own language; pick proofreading languages by code

- **Type in…** on search boxes and the proofreading text (jquery.ime, vendored with the input methods of 23 languages): Kannada, Hindi, Tamil and more on any keyboard, following the portal's language, with the choice kept in the browser. It loads only when turned on.
- Proofreading no longer lists every installed language: the page's languages are buttons, and a language is added (or set for one zone) by typing its code or part of its name, with suggestions as you type.
- Tests: the vendored input-method lists, and the language box's matching. Documented in the reader guide, staff guide, technology map and accessibility page.

## 0.70.1 (2026-10-07): About me meets more of WCAG 2.2 AA

- The About me page names its fields to browsers (autocomplete), says each character limit, shows and announces the reason when a save fails, locks the form until the saved answers arrive, and has larger tick boxes and radios.
- The page joins the CI accessibility check (axe-core). The accessibility page lists what was found, what was fixed, and what has been done release by release.

## 0.70.0 (2026-10-07): Help for signing in, and the documentation brought up to date

- New help pages: **Signing in, your account and About me** (readers, on the portal) and **Sign-in email and sign-ups** (administrators, in the Desk), linked from the About me page and the Outgoing email dialog; the Reader Request screen's Help opens the sign-up choices.
- Architecture, Connections, Operations, Server, Staff guide, Getting started, Access, Roadmap, Development and the README now cover outgoing email, About me and volunteers, Log QA, folding Server sections, gentle upgrades and the search queue's Task history and repair.

## 0.69.3 (2026-10-07): Saving the outgoing email account works when Frappe already has one for that address

- Saving the outgoing email account no longer fails when Frappe already has an account for the same address (its addresses are unique, so a Gmail account made earlier in Frappe's own form blocked the save). That account is used and made the default. Gmail app passwords pasted with their spaces are cleaned up.

## 0.69.2 (2026-10-07): Retaking the help pictures logs in through Frappe's own call, and says why it can't

- `scripts/screenshots.py` now logs in with Frappe's login call instead of typing into the login page, so no change to that
  page's markup can stop it. When Frappe refuses (a wrong or changed Administrator password, two-factor on), it says so with the
  reason and how to give the right password (`RD_PASSWORD='…' ./resdesk.sh screenshots --site`), instead of waiting 20 seconds

## 0.69.1 (2026-10-07): Background Jobs → Task history says what its number is doing

- The search engine's **Task history** number counts every task it remembers, waiting or done, so it moves only when tasks are
  added or cleared, not as the engine works through them, which made it look stuck. It now splits the total into done and
  waiting or running, shows how many tasks were added and how many finished in the last hour, and says when the total falls

## 0.69.0 (2026-10-07): Gentle upgrades: restart only what a release needs

- **`./upgrade.sh --gentle`** (Docker; `UPGRADE_GENTLE=1` in `.env`; *Gentle* in the Server page's upgrade box): looks at the files
  the release changes and says what it will restart. A release of documents, screens, styles or data definitions restarts the web
  part only and **leaves the workers running**, so ingests and page-text sending carry on. A release with Python the workers run
  restarts the web part first and then **the workers one at a time**, each finishing its job first (`UPGRADE_WORKER_GRACE`,
  20 minutes by default), while the others carry on. A change to the images, services or Frappe restarts everything, as before
- Workers now get `WORKER_STOP_GRACE` (2 minutes by default) to finish their job when stopped, instead of being killed after 10 seconds
- The database, Redis and the search engine are restarted by an upgrade only when their image changes (so indexing never stops
  for an ordinary release): now written down in the operations guide
- `--gentle` comes with the upgrade script of this release, so it works from the upgrade after the one that installs it
  (restart the updater helper to use it from the Server page)

## 0.68.7 (2026-10-07): Server page: Log QA, and sections that fold away

- **Server → Logs → Log QA**: the Error Log matched to the releases that fixed its errors. Green: fixed in a release you run, and
  logged before it was installed, so safe to ignore. Orange: fixed in a release you have not installed yet. Red: logged *after* the
  fix was installed, so the fix did not stop it and it needs a look. Entries it does not recognise are listed to look at, and
  **Clear the resolved entries** forgets the green ones (and the notes of things repaired by itself); nothing else is touched.
  Each upgrade records when a version became the installed one, which is how it tells before from after
- The Errors tab marks the same entries with the same verdict
- **Every section of the Server page folds away.** Health, Updates and Logs are open to begin with and the rest are folded; a
  button on each section's title opens or folds it, **Fold all sections / Open all sections** do it all at once, and the choice is
  remembered in this browser. A link to Requirements from Health opens it

## 0.68.6 (2026-10-07): "Send now" no longer fails on a page-text sender that was stopped half-way

- A page-text sender whose worker died (a restart, running out of memory) left a half-written record in Redis, and *Send now*
  (and the ten-minute turn) then failed with `KeyError: b'created_at'`. The record is now cleared and the sender queued again
  (the event is noted in the Error Log)

## 0.68.5 (2026-10-07): Changing mail provider: the old failed emails no longer look like the new error

- After a change of provider (Resend to Gmail, say) the Outgoing email box kept showing the previous provider's error for the
  emails that had failed. It now says plainly that it is the earlier try, resends the failed emails once the new test works
  (saying how many still fail, and why), and has **Forget the failed emails** for ones you do not want sent

## 0.68.4 (2026-10-07): Retaking the help pictures works with Frappe 16.50's login page

- `scripts/screenshots.py` waited for a login button class that Frappe 16.50 no longer uses ("Timeout waiting for
  .btn-login", no pictures taken). It now logs in the way a person does (Enter in the password box), and says plainly when the
  user name or password is refused

## 0.68.3 (2026-10-07): Saving the email settings no longer fails with a server error

- Making Research Desk's mail account the default made Frappe re-save, and live-test, every other default mail account:
  one older account with a wrong setting turned the whole save into a "500". The others now just lose the default, and any
  other failure is shown in plain words (and logged in the Error Log) instead of a server error

## 0.68.2 (2026-10-07): Connections: links to lists open (Library Systems, Ingest Profiles and the rest)

- The Connections screen encoded the address of each list twice, so *Library systems*, *Ingest profiles*, *Push targets* and
  every other button that opens a list with a space in its name said "Page rd%20library%20system not found". They open now

## 0.68.1 (2026-10-07): Resend as a one-click mail provider

- Connections → Outgoing email has a **Resend** choice: server `smtp.resend.com`, login `resend`, your Resend API key as the
  password, and the sender address on a domain verified in Resend

## 0.68.0 (2026-10-07): About me: profiles, volunteers and support needs

- **/library/profile** (Account menu → About me; new members are invited to it): a short optional form: a person or an
  organisation, role, place, website, a few words, whether the library may name them as a contributor
- **Would you like to help?** tick to offer to review deposits and catalogue records, or to proofread page text, with a note of
  languages, subjects or time; managers are notified and give the role in one click from Desk → Reader Profiles
- **Support (private)**: blind, low vision, deaf or hard of hearing, motor, dyslexia, other, and what would help. Seen only by the
  person and managers; never shown publicly

## 0.67.0 (2026-10-07): sign-in and sign-up emails: set up outgoing mail in two minutes

- **Why people got no sign-in email:** a new install has no outgoing mail account, and Frappe sends every sign-in link,
  sign-up confirmation and password reset through one. Nothing was ever sent
- **Connections → People and sign-in → Outgoing email**: pick the provider (Gmail, Microsoft 365, Zoho, SES, Brevo or
  another), enter the mailbox and an app password, and it saves and sends a real test at once, naming what is wrong in
  plain words ("the password was refused: use an app password")
- Server health shows **Outgoing email** (red when sign-up is open and no mail is set up, or when emails are failing);
  emails that failed are sent again once it works

## 0.66.4 (2026-10-07): Background Jobs says when page text is being sent, not "held back"

- While the page-text sender is working, the Search queue now says so ("Page text is being sent ... Nothing is stuck;
  the engine's speed sets the pace") instead of "held back ... goes when it has fewer than 150". The sender adds
  more as the engine clears below 300; the 150 is only when a new sender starts

## 0.66.3 (2026-10-06): Frappe is updated with the app when a release needs it; the library's logo on Frappe 16.50

- Each release names the Frappe it needs (`__frappe_min__`): an upgrade whose target needs a newer Frappe than the server has updates
  Frappe too, even with `--no-frappe`, and the Server page's upgrade box ticks and locks "Also update
  Frappe" and says why
- **The library's own logo** shows on the Desk's app icon again on Frappe 16.50 and later (it took
  the app's default icon there)

## 0.66.2 (2026-10-06): Desk pages sit in from the sidebar

- Research Desk's own Desk pages (Review Queue, Connections, Authorities, People & Roles, Background
  Jobs, Server, Portal Translations, Help) had no margin and touched the sidebar; they now have the
  same side margins as Frappe's lists, narrower on a phone
- Portal Translations is in the Research Desk sidebar (it showed another sidebar before)
- On a phone, a Research Desk page whose table is wider than the screen scrolls sideways instead of
  being cut off (the Server page's health list)
- **Works with Frappe 16.50**: from 16.50 an app can no longer rewrite the Desk's sidebar on a site,
  so the Research Desk sidebar is shipped as a `Sidebar` file (made from the same list by
  `scripts/make_sidebar_json.py`), switched-off features' screens are taken out of what the Desk is
  sent, a standard workspace keeps its shipped layout while its links follow the features, and the
  Desk-only scope trims the new sidebar payload too. Earlier Frappe 16 keeps working as before
- **Creative Commons licences show their badge**: a book's licence appears as the CC badge (BY, BY-SA,
  BY-NC, BY-NC-SA, BY-ND, BY-NC-ND, CC0, Public Domain Mark) with its name, linked to the licence's
  own page, instead of the bare address. The badges are served by the portal itself (no request to
  another server); a licence that is not a Creative Commons one stays a plain link

## 0.66.1 (2026-10-06): Connections: every outside system, by kind, in one place

- **Research Desk → Exchange → Connections** lists everything the library shares with or takes from
  other systems, by kind: Internet Archive, Wikimedia, library systems, repositories and deposit,
  e-books and offline, open standards for others to reach the library, import and export, and
  webhooks. Each card says what it does, whether it is on or connected for you, who may use it, and
  has the buttons that open the right screen (with the addresses to copy for OAI-PMH, SRU, OPDS,
  IIIF and the COUNTER report). A connection your role does not use is shown greyed out, not hidden
- [Connections](docs/connections.md)

## 0.66.0 (2026-10-06): Give a book to the Internet Archive

- **Send to the Internet Archive** from Research Desk. A person with an archive.org account
  connects its keys once (Desk → My archive.org Account, or the box on the deposit page), then
  sends a book: Actions → Send to the Internet Archive. A review shows the identifier, collection,
  account, licence and files; nothing goes without it, and the sender confirms the work is theirs to
  give. The upload runs in the background and the book records Queued, Uploading, On archive.org or
  Failed (send again to resume)
- **Always public.** Only a book that is public here, has a licence and has its files on this server
  can go; Research Desk never makes a dark or hidden item
- **Who:** depositors send their own accepted deposit (from the deposit page), under their own
  account, into the library's collection (Settings → Catalogue → Internet Archive). Library staff
  send any such book, choose the collection, and may send under a shared account kept on a Push
  Target (Internet Archive). Keys are never shown, to administrators or in the browser
- [Giving a book to the Internet Archive](docs/archive-upload.md)
- The accessibility check opens Page & text logged in, since it is for members

## 0.65.2 (2026-10-06): Page & text and the text downloads are for members

- **Page & text**, its page images, notes and read aloud, and **The text, to read your way** (the
  accessible EPUB and plain text) now need a login as a reader or staff, on every book, even a
  Public one, to look after bandwidth and make scraping harder. Visitors who are not logged in
  still see the details, citations and the book reader, with a note on the book page that says why
  and a Log in button. The page, page image and text download addresses refuse them too

## 0.65.1 (2026-10-06): A super admin for Servants of Knowledge; footer; busy-database fixes

- **SOK Super Admin**: a role for Servants of Knowledge to manage the installation as a whole.
  Librarians with the manager role still run the library, but Settings shows the Features tab,
  the Server tab, access and sign-up setup, the usage statistics service, search engine
  address and key, ARKs, DOIs, machine draft engines, preservation and second-copy storage
  read-only to them; the Server page's upgrades, restarts, resources and tool installs, the
  worker priority and the features' Turn On button are the super admin's. Only a super admin
  (or System Manager) gives the super admin and System Manager roles or changes such an account.
  A super admin is also a manager
- The portal footer reads **Built on Frappe by ServantsOfKnowledge**
- Fixed errors in the background: sending page text to search (`send_pending`) and reindexing a
  book (`reindex_book`) failed with *Record has changed since last read* (1020) when something
  else changed the book meanwhile; they now read again from a fresh snapshot (up to three
  tries) instead of failing

## 0.65.0 (2026-10-06): SRU and COUNTER style usage reports

- **SRU 1.2** at `/sru`: older library systems, union catalogues and Z39.50 gateways can search the
  catalogue with CQL (title, author, subject, identifier, date, language; and, or, not; brackets)
  and get MARCXML or Dublin Core records, for the records OAI-PMH shares. No arguments gives the
  explain record. Mistakes come back as SRU diagnostics. Switched off with the *Sharing metadata*
  feature
- **Usage reports in COUNTER form**: managers download the Title Master Report (Release 5 style)
  as JSON or a spreadsheet table, by month, from the built-in page views: total and unique item
  investigations. Requests are not recorded, and the report says so (exception 3040)
- Holdings, patrons and circulation staying in Koha is now stated in the Koha page as a design
  decision, and the roadmap items for these three are closed

## 0.64.2 (2026-10-06): Technology map

- A new help page, **Technology map**: every runtime service, tool, library, outside service and
  standard Research Desk uses, what each is configured for, where it is set, where its files live,
  and which components each feature needs

## 0.64.1 (2026-10-06): Documentation brought up to date

- The README, the architecture page (components diagram, data model, new sections on kinds of
  material, archival description, machine drafts, giving back to Wikimedia and taking the library
  away, the integrations and fit tables), the staff guide, reader guide, getting started, ingesting,
  access, searching and preservation pages now describe everything up to 0.64
- The installer's three institution questions are in Getting started; re-OCR is described for books
  with a PDF or leaf photographs too

## 0.64.0 (2026-10-05): Archival description

- **Archival Description** (Desk, and the *Archival description* feature): papers described as a
  hierarchy of fonds, sub-fonds, collection, series, sub-series, file and item, with the ISAD(G) fields
  (reference code, title, level, dates, extent, creator, history, scope and content, arrangement,
  access and reproduction conditions, language, finding aids, related units, notes), a tree view, and
  rules for what may sit under what
- Digitised items are placed in the hierarchy (*Part of (Archival Description)* on the item); the
  item's page shows where it sits
- The portal's **/library/archive**: fonds and collections, and a page per unit with its description,
  parts and digitised items; a unit shows only when everything above it is published and visible to the reader
- **EAD3** finding aids of a fonds or collection, from the Desk and the portal
- On for archives, university repositories and manuscript libraries and archives; a library that chose
  its kinds gets it as they say on upgrade

## 0.63.0 (2026-10-05): Machine drafts of transcripts

- **Draft the Transcript (Speech to Text)** for recordings held here, with `faster-whisper` or the
  `whisper` command; **Draft the Text of the Leaves** for manuscripts, with Tesseract or Kraken
  (a recognition model for the script). Both run in the background on the library's own server
- Drafts are *Machine* page versions: searchable at once, for a person to proofread, never over a
  person's work, replaced only by a newer machine draft, and never shared as ground truth
- Settings → *Machine Drafts*: the speech model size, the handwriting engine and the Kraken model file

## 0.62.0 (2026-10-05): Offline copies and Kiwix

- **Exports → Offline copy (zip, for Kiwix)**: a collection as a folder of web pages with a search
  box, a page per book (details, cover, downloads) and the text where the library holds it. It opens
  with no server and no internet
- A **ZIM file** for Kiwix apps and hotspots is made too when the server has `zimwriterfs`; otherwise the
  zip carries the command to make it
- Only books open to read and public get their files and text; the rest are listed by their details

## 0.61.0 (2026-10-05): E-reader catalogue, EPUB text, fewer fields

- **OPDS** at `/opds`: the library as a catalogue for e-reader apps (KOReader, Thorium, Moon+ Reader…):
  newest books, collections, search, covers and a download link for every file, under the portal's
  access rules
- **EPUB text**: the text of EPUB (and plain text or HTML) books in a Calibre library is read, so they
  are found by words inside them. Previously only PDFs were
- **The whole guide as an EPUB**: `python3 scripts/docs_epub.py` makes one book of every help page (readers,
  staff, administrators) with the pictures, links between pages and a contents list; each release carries it
- Help pages brought up to date (roadmap, source tree, installer kinds, image service level, ground truth,
  Calibre text, OPDS), the help pictures retaken, and two pages' stray `<tags>` fixed
- Libraries without the **manuscripts** or **photographs** feature no longer see those sections on an
  item's form (unless the item already has such details)

## 0.60.0 (2026-10-05): Ground truth released by the people who made it

- Everyone who proofreads or validates is asked to **release their corrections under an open licence of
  their choice** (CC0, CC BY or CC BY-SA), and whether they may be named: Research Desk → *My Release for
  Ground Truth*, with an invitation on the proofreading page. Withdrawing is deleting the record
- A ground-truth set now carries a page only if everyone who proofread or validated it has released it
  under a licence the set can carry (CC0 allows any, CC BY allows BY and BY-SA, BY-SA allows only BY-SA).
  The set's form says how many pages were left out and whom to ask. Settings → Ground Truth →
  *Only Pages Their Proofreaders Released* (on) can be switched off for libraries with written agreement
- **Review before release**: *Review the Set* shows a spread of the pages, the licence and the pages left
  out; *Mark Reviewed* is needed before a set goes on the portal (making it again clears it)
- Names in a set come from each person's own release, not from a library-wide switch

## 0.59.0 (2026-10-05): Photographs to Wikimedia Commons

- **Actions → Send to Wikimedia Commons** on a photograph: uploads the original under the sender's own
  Wikimedia account, with a description page (Information template, licence, author, place, categories)
  and a *depicts* statement for each Wikidata item the photograph names
- Reviewed before sending: the file name (editable), description and categories, the description page as
  Commons will get it, whether Commons already has the file (checksum), whether the name is taken and
  whether each category exists. The sender confirms the photograph is theirs to give under the licence
- Only free licences go (CC0, CC BY, CC BY-SA, public domain); a photograph with no author, not open to
  read, or without its original is refused with the reason; Commons' warnings are never overridden
- The item records the Commons file, who sent it and when. Tokens now ask for *Upload new files* too

## 0.58.1 (2026-10-05): Libraries and archives keep manuscripts and photographs

- Manuscripts and palm leaves, and photographs, are included for **every kind of library and archive**
  (small library, public research portal, members-only, archive, university or repository); only the
  language-technology partner kind leaves them out. The special kind is now called **Manuscript library or
  archive**. A library that had chosen its kinds gets the two features as they say on upgrade

## 0.58.0 (2026-10-05): Manuscripts and photographs, as profiled features

- **Manuscripts and palm leaves** and **Photographs** are now features of the institutions that keep them
  (eighteen features in all). Two new institution kinds, **Manuscript or palm-leaf library** and
  **Photograph archive** (the installer's 7 and 8), switch them on; the other kinds do not. Off means not
  collected: a manuscript folder or a photograph is skipped, leaf labelling is refused, the transcription list goes.
  A library that had chosen its kinds gets the new features as they say; one that chose none keeps every feature on
- **Photographs as items**: tick *Each Image Is a Photograph* on a folder profile and every JPEG, PNG or TIFF
  is a photograph with its EXIF (taken on, camera, photographer, place), its own words from a `<name>.json`
  (who is shown, where, the event, the Wikidata items it depicts, subjects, licence), a **SHA-256 of the
  original** (checked again if the file changes), a zoom viewer, a IIIF manifest and image service
- A book of photographs opens in Page & text, as it has no PDF to show
- See [Photographs](docs/photographs.md); contributing photographs to Wikimedia Commons follows

## 0.57.0 (2026-10-05): Audio and video

- **Recordings**: in a Folder or Server profile, a media file (MP3, M4A, AAC, OGG, OPUS, WAV, FLAC, MP4,
  M4V, WEBM, OGV) is an item, with the files of the same name belonging to it: more formats, a WebVTT
  or SRT transcript, a poster and a `<name>.json` of details (title, authors, language, speakers, place,
  recorded on, the speaker's consent). Its length is read from the file
- **From archive.org**: an Internet Archive profile can **Also Bring in Audio and Video** (audio, video, live
  music), played from archive.org, with the item's own WebVTT or SRT transcript
- **A player with a time-coded transcript**: the transcript is kept as segments (pages with a start and an
  end), so search finds words in a recording, a hit opens it at that moment (`?page=`), the segment being
  played is followed, a click plays from there, and proofreaders correct a segment in place, a second
  person validating it. A recording with no transcript gets blank segments to transcribe (Item → Actions →
  *Read the Length*, *Lay out Transcript Segments*)
- **Captions** for a video's player from the current transcript, a **IIIF** A/V manifest (a canvas with a
  duration, the transcript as time-range annotations), range requests so a player can skip about
- A new feature, **Audio and video** (sixteen now), in Settings → Features and in the *Public research portal* and
  *Archive* profiles; off means not collected; see [Audio and video](docs/audio-video.md). Adds the
  mutagen library to read lengths (ffprobe is the fallback; plain WAV needs neither)

## 0.56.0 (2026-10-05): One sidebar, and no way into Frappe's desktop

- **Research Desk's sidebar holds every screen**, in sections: Catalogue (profiles, runs, items,
  collections, deposits, review, authorities), Exchange (exports, imports, library systems, push
  targets), Readers and Research, Keeping, Running the Library, and **Administration**: Frappe's
  users, roles, permissions, system settings, email, logs, files, translations and data import,
  for System Managers only. Switched-off features' screens leave it
- **Frappe's desktop is closed** for everyone, Administrator included: its apps screen is gone,
  its home icon is hidden and its address leads back to Research Desk; opening a Frappe screen from
  Administration keeps Research Desk's sidebar. *What Staff See in the Desk* has a new default,
  *Research Desk only, for everyone*; the other choices give Frappe's desktop back to Administrator,
  to System Managers or to everyone. A library on the old default is moved to the new one

## 0.55.0 (2026-10-05): Folders of photographs and deep zoom

- **A folder of photographs is a book**: a folder of JPEG, PNG or TIFF images (a palm-leaf bundle,
  a manuscript, a volume shot page by page) with no `_meta.xml` and no PDF is catalogued as one
  book in a Folder or Server source; its leaves are the images in natural order. An optional
  `bundle.json` gives its details (title, authors, language, and the manuscript's own fields).
  Photographs stay where they are; printed ones (`"item_type": "Book"`) are read with OCR, a
  manuscript is transcribed by people
- **IIIF Image API at level 2** for every page drawn here: regions, any size, quarter turns and
  mirroring, colour, grey or black and white, JPEG or PNG, with 512-pixel tiles listed so
  deep-zoom viewers load only what they show
- **Zoom** beside every page image: full screen, wheel/pinch, drag, quarter turn, keyboard; the
  portal gives a photograph at screen size and the whole photograph to the viewer
- See [folders of photographs](docs/local-folders.md) and [Manuscripts and palm leaves](docs/manuscripts.md)

## 0.54.0 (2026-10-05): Manuscripts and palm leaves

- **A manuscript's own details**: a *Manuscript* section on the book (holding institution,
  shelfmark, material, script, leaves, dimensions, condition, scribe, date copied, works
  contained, colophon, provenance), shown on the book's page and in its IIIF manifest
- **Label the Leaves** (Item → Actions): photographs 1, 2, 3… become *1a, 1b, 2a…* (or *r/v*, or
  plain numbers), with images before and after the leaves named *front n* and *end n*, previewed
  before saving; the labels follow into the reader, search, page citations and IIIF canvases
- **Transcribing from nothing**: a manuscript opens Page & text with Proofread even before any text
  exists; the first transcribed leaf makes the book searchable as text; the Proofreading page lists
  manuscripts to transcribe, the least done first; see [Manuscripts and palm leaves](docs/manuscripts.md)

## 0.53.0 (2026-10-05): Repository deposit

- **People can deposit their own work** on the portal (`/library/deposit`): details, licence (CC0,
  CC-BY, CC-BY-SA, CC-BY-NC or all rights reserved), who may read the files, an optional
  **embargo date**, the files (a SHA-256 taken of each on arrival) and a declaration that they may
  share the work. New role **ResDesk Depositor**; staff can deposit on someone's behalf
- **Review in the Desk** (Research Desk → Deposits): checks for files already deposited and books
  with the same title, then *Accept*, *Ask for Changes* or *Reject*, with the depositor mailed.
  Nobody reviews their own deposit (a System Manager can, for a one-person library)
- An accepted deposit becomes a book in the catalogue like any book in a folder (a PDF's text
  searchable, other formats downloadable, listed in the chosen collection, details locked, access as
  chosen); an embargo keeps the files for logged-in readers until its date and then lifts itself
- A new feature, **Repository deposit** (fifteen now), in Settings → Features and in the
  *University or repository front* profile; see [Repository deposit](docs/deposit.md)

## 0.52.0 (2026-10-05): A small Calibre collection to take away

- **Export → Calibre library (zip)**: any set of books the Export screen can choose (a
  collection, a search, selected books, a profile) written as folders Calibre adds in one step:
  `Author/Title (n)/` with each book's files, `metadata.opf` and `cover.jpg`. **Estimate Size**
  says what it will hold before it is made; the zip is built in the background
- Only files held here go in (folder and Calibre sources, preservation copies), never a book
  that is not open to read. Books whose files live elsewhere (archive.org, repositories,
  Wikisource) are listed in `not-included.csv` with a link to where they are
- See [Books from a Calibre library](docs/calibre.md#making-a-small-calibre-collection)

## 0.51.0 (2026-10-05): Books from a Calibre library

- **Import a Calibre library**: a Folder or Server profile whose location holds a Calibre
  `metadata.db` brings in every book with its title, authors, date, publisher, languages, tags,
  series, description, ISBN and cover; identifiers, rating and custom columns stay with the
  source record. The library is opened read-only and never changed; a later run updates only
  the books Calibre records as changed
- A book's files are listed on it: PDFs are read for their text as any PDF is, and EPUB, MOBI
  and other formats are catalogued with **Download EPUB / MOBI…** buttons on the book's page,
  by the book's own access (their text is a follow-up)
- Identifiers come from Calibre's own book id, so they survive a rebuilt or moved library; see
  [Books from a Calibre library](docs/calibre.md)

## 0.50.0 (2026-10-05): Send your corrections back to Wikisource

- **Item → Actions → Send to Wikisource** for books from Wikisource: your own proofreading goes
  back as *proofread* pages and your own validation as *validated* pages, each as an edit under
  your own Wikimedia account, after you review a diff of every page
- Careful by design: only your own work; nothing already validated, nothing proofread there
  that you changed, nothing with markup plain text would lose, no page created; every edit names
  the revision you reviewed so a page changed meanwhile is refused and reported; 25 pages at a
  time, one by one
- Only when the library's Ground truth licence is CC0, CC-BY or CC-BY-SA (Wikisource's text is
  CC BY-SA 4.0); [Giving back to Wikimedia](docs/wikimedia.md)

## 0.49.0 (2026-10-05): Give back to Wikimedia under your own account

- **My Wikimedia Account** (Desk → Research Desk): each person connects their own Wikimedia
  account once, by pasting the access token of an owner-only OAuth 2.0 consumer they register
  on meta.wikimedia.org (no approval wait; it works on Wikidata, Wikisource and Commons alike).
  The token is checked with Wikimedia, kept encrypted, readable by nobody else (administrators
  included) and used only for edits that person asks for
- **Authorities → Give back** gains *Send as {username}*: names and author links for Wikidata
  go to Wikidata under that person's own account, so its history credits them, with no bot flag
  and with the wiki's lag limits respected. The shared Push Target still works for a library's
  own bot
- Documented in [Giving back to Wikimedia](docs/wikimedia.md)

## 0.48.0 (2026-10-05): Books from Wikisource

- **A new source, Wikisource**: an Ingest Profile names a Wikisource (`kn.wikisource.org`,
  `sa.wikisource.org`, any language's) and a category of Index pages and/or a list of them. Each
  Index page becomes a book with its details, and the text of its pages, taken at the level you
  choose (any text, proofread or validated), becomes its page text: searchable inside the text,
  readable beside the page image, with the text source saying whether it is all proofread
- Page images are drawn by Wikisource from the scan; the book links to its Index page and the
  scan, and is a [IIIF manifest](docs/iiif.md) too. The record says the text is CC BY-SA 4.0
- **Check Wikisource** on the profile counts the Index pages and shows the first book
- Part of *Books from repositories* in Settings → Features
- Docs: [Books from Wikisource](docs/wikisource.md)

## 0.47.0 (2026-10-05): IIIF

- **Every book is a IIIF manifest** (`/iiif/<book>/manifest`, Presentation 3.0): its metadata, one
  canvas per page with the page image, the PDF, MARCXML and archive.org's own manifest as links,
  the licence when it is a Creative Commons or rightsstatements.org one, and the text of each page
  as an annotation. Mirador, Universal Viewer and other IIIF viewers open it; a book's **IIIF**
  button is the address
- **Collections** (`/iiif/collection`, `/iiif/collection/<name>`) list the manifests, with
  sub-collections, in pages of 200
- **An image service (IIIF Image API 3.0, level 0)** for books whose pages are drawn here from a
  PDF (repositories, the library's folders): the whole page at `max`, 400, 800 or 1600 px
- Access is as on the portal: members-only books need a login, are never cached publicly and are
  not open to viewers on other sites; public ones are. Part of *Sharing metadata* in Settings →
  Features
- Docs: [IIIF](docs/iiif.md)

## 0.46.2 (2026-10-05): Help pictures for members-only libraries

- **Retake help pictures** works for a members-only portal: when visitors are sent to the login
  page, the portal pictures are taken as a temporary reader account (*Help Pictures Reader*,
  switched off afterwards) instead of showing the login page
- A picture of **Settings → Features** in the staff guide
- The temporary accounts are switched back on correctly on the second retake (the first retake
  made them; later ones failed on setting the new password)

## 0.46.1 (2026-10-05): Why page text is waiting, and Send now

- **Background Jobs → Search queue** says **why** page text waiting to be sent is not moving
  (on hold, background work paused, scheduler off, page-level search off, the engine busy, or the
  engine finishing nothing), and has a **Send now** button for managers that starts sending at
  once instead of at the next ten-minute turn
- Docs: [Operations → Search queue](docs/operations.md#the-search-queue)

## 0.46.0 (2026-10-05): The institution's profile at install

- `./install.sh` asks **what kind of institution** this is (numbers that combine, e.g. `2,4`), the
  **books' languages** for OCR and **about how many books**, or takes `--profile`, `--languages`
  and `--books`. The new site starts with those profiles' features on, the image carries only the
  OCR models the books need (English is always added; `all` for every one), and a catalogue of
  50,000 books or more gets the *server* resource preset. With no answer every feature starts on,
  as before
- Docs: [Installation → Docker: one command](docs/installation.md#docker-one-command)

## 0.45.0 (2026-10-05): Features and institution profiles

- **Settings → Features**: say what kind of institution the library is (small library or school,
  public research portal, members-only institution, archive, university or repository front,
  language-technology partner). The kinds **combine**: ticking several switches on the features
  they all need, and the resource preset to the largest of theirs
- **Fourteen features can be switched off**: page-level search, OCR, proofreading, readers'
  notes, authority control, the review queue, preservation, identifiers, books from folders,
  from repositories, library systems, sharing metadata, reader accounts and statistics. Off means
  **not collected**: scheduled work stops, the Desk's screens for it go, and nothing new of its
  kind is made. What exists stays, and who sees it is still decided by access (roles, visibility)
- **Suggestions from the data**: scans with no text while OCR is off, members-only books while
  reader accounts are off, folders waiting while books from folders is off… shown with the
  numbers and a **Turn on** button on the Features tab and the Research Desk workspace
- Docs: [Staff guide → Features and your institution](docs/staff-guide.md#features-and-your-institution)

## 0.44.3 (2026-10-05): Collection pictures shown whole

- Collection pictures are shown whole, on the collections page and on each collection's page,
  instead of being cropped to fill the box: logos and wide banners alike

## 0.44.2 (2026-10-05): Every OCR language

- Tesseract now comes with **every language model** it has (Debian's `tesseract-ocr-all`), in the
  Docker image and on native installs, so Server → Requirements no longer reports missing models
  for books in Urdu, Nepali, Assamese or any other language. A smaller image is still possible
  with a list in `OCR_LANGS` (`.env`)

## 0.44.1 (2026-10-05): Help pages never stuck on an old version

- **Help pictures follow upgrades**: the pictures that come with Research Desk carry the version
  in their address, so browsers fetch the new ones after an upgrade instead of showing the ones
  they kept. A library's own pictures (*Retake help pictures*) stand in only while the screen they
  show is unchanged; once an upgrade changes it, the help shows the new picture again and the
  Server page says how many to retake
- Pictures of the Desk are taken as a staff account (*Help Pictures*), so they show what staff see
- Help brought up to date: the Research Desk workspace (review queue, authorities, library
  systems), the Library Systems screen, catalogue links and collection pictures on the portal

## 0.44.0 (2026-10-05): Collection pictures from archive.org

- Collections that mirror archive.org get **that collection's own picture** (its curators' logo,
  or the image archive.org shows), copied here when the collection is made and filled in for any
  mirrored collection without one, existing ones included after the upgrade
- **Librarians stay in charge**: an uploaded cover is never replaced; **Get Image from
  archive.org** on a collection takes it again, or borrows any archive.org collection's or book's
  picture for a collection of your own; *Use archive.org's Image* turns it off; the Collections
  list's menu fills in every missing one
- Docs: [Collection images](docs/collections-and-metadata.md#collection-images)

## 0.43.0 (2026-10-05): Staff work in Research Desk

- **The Desk shows only Research Desk** to librarians, cataloguers and managers (System
  Managers included): Frappe's own workspaces (Build, Users, Website, Integrations, Printing,
  Email…) are gone from the sidebar, the apps screen and search, and everyone lands in Research
  Desk. Roles still decide what a person may do; People & Roles, Users, Background Jobs and the
  Server page stay linked from Research Desk
- The built-in **Administrator** account keeps everything, as the way into Frappe's own tools.
  Settings → Readers & Access → **The Desk** can also let System Managers see everything, or
  turn the restriction off
- Docs: [Staff guide → Only Research Desk in the Desk](docs/staff-guide.md#only-research-desk-in-the-desk)

## 0.42.0 (2026-10-22): The library's own catalogue, linked

- **Desk → Library Systems**: bring in the catalogue of Koha (or Evergreen, SOUL, e-Granthalaya,
  any system) from a MARC export (MARCXML or ISO 2709) or its OAI-PMH server, and see which of
  its records are books here: by the archive.org link already in a record, by ISBN, or by title
  (in its own script or romanised), authors and year. Confident matches are linked; unsure ones
  wait under **Records to Review** for a cataloguer (*This is the book* / *Not a Match*), and a
  person's decision is kept through later imports
- **Links sent back**: through a Koha Push Target each linked biblio gets an 856 link to the
  book here (and to archive.org), fetched fresh and otherwise untouched; for other systems,
  **Download Records With Links** (MARCXML to overlay)
- Book pages link to the library's own record (*In <library>'s catalogue*); records with no
  match can be catalogued here too, so print-only books are found on the portal
- Docs: [Koha & interoperability → Option E](docs/koha.md#option-e-bring-the-librarys-catalogue-in-link-it-send-the-links-back)

## 0.41.0 (2026-10-21): Findable and secure by default

- **Search engines**: `/sitemap.xml` lists every published public book (parts of 40,000), the
  collections and the About page; `/robots.txt` points to it and keeps crawlers out of the Desk,
  the API, proofreading, notes and searches (your own lines from Website Settings are kept).
  Every portal page has a description (made from the catalogue when a book has none), its
  cover for link previews (Open Graph, Twitter), a canonical address and the same page in each
  portal language (`hreflang`); searches and filtered lists are not indexed; the home page
  describes the library and its search box (schema.org). A members-only portal turns crawlers
  away
- **Security headers** on every response: no content sniffing, no framing by other sites, no
  plugins, forms only to the portal, a strict referrer, HSTS over HTTPS
- **Logins**: an account is locked for 5 minutes after 5 wrong passwords, and strong passwords
  are required (from Frappe's 10 tries and 1 minute; settings a library chose itself are kept)
- **Server → Security** checks: HTTPS, the Administrator password still `admin`, developer
  mode, password strength, lock-out, two-factor login, the search engine's key; alerts like the
  other checks
- Links from outside (a repository record's PDF and web page) are fetched only on the public
  internet, never on this server's network; redirects are checked at every hop
- Docs: [Server → Security](docs/server.md#security) and [Search engines](docs/server.md#search-engines)

## 0.40.0 (2026-10-20): Scans without text, loose PDFs; the Desk in its own language

- **The Desk keeps your account's language.** The portal's language switch changed the
  account's language of whoever was logged in, so staff who looked at the portal in Kannada got
  a half-Kannada Desk. The switch is now for the portal only (a cookie); the portal follows it
  for logged-in readers too. Staff accounts it had changed go back to the site's language on
  upgrade (choose another under *My Settings → Language* if you want it)
- **Scans without text are read with OCR** as they come in (Settings → Catalogue → *Read Scans
  with OCR*, on): a book whose PDF has no text layer, from a repository or your folders, is
  read with Tesseract in the background in its languages; the text is kept here and is the
  book's text for search, *Page & text* and proofreading. **Read with OCR** on the book's form
- **Loose PDFs are books**: in a folder with no `_meta.xml`, each PDF is catalogued from its
  title and author (or its file name), its text layer read, or OCR'd when it is a scan
- **Page images for books not on archive.org**: drawn from their PDF for *Page & text*,
  proofreading and re-OCR (poppler's `pdftoppm`, now in the Docker image and the native
  installs; Server → Requirements shows it)
- Folder books with a PDF but no OCR files get the PDF's text layer

## 0.39.0 (2026-10-19): Books from repositories (DSpace, EPrints, OAI-PMH)

- **A new source for Ingest Profiles: Repository (OAI-PMH).** Give a DSpace, EPrints, Islandora,
  OJS or other repository's OAI-PMH address (and a set, if you want only one community or
  collection): its records are catalogued with the same clean-up as archive.org's (languages,
  the year of publication rather than the day deposited, authors, subjects, licences, theses
  and reports as such), the repository's name as the books' collection. Each record's PDF is
  found (in the record, or on its web page from `citation_pdf_url`) and its text layer becomes
  the book's page text, page by page, for search inside the book and *Page & text*
- Later runs ask only for records changed since the last harvest; records the repository
  deleted are taken off the portal (and come back if restored); unchanged records aren't fetched
  again. Scans with no text are catalogued and wait for OCR (next release)
- **Check Repository** on the profile: the repository's name, its sets and one record as it will
  be catalogued, with its web page and PDF
- A repository's book page links to **the PDF** and **the record in its repository**; the
  repository stays the store of record
- *Removed from archive.org* is now *Removed from Its Source*
- Docs: [Books from repositories](docs/repositories.md); the architecture's integrations table

## 0.38.1 (2026-10-18): A quieter search engine

- The search engine is sent only real work. Index settings go only when they differ from what it
  has; before, every ingest run, re-index and migration sent them again. Catalogue edits that
  change nothing it keeps send nothing, and a book's pages are rewritten only when a field they
  carry for filtering changed. Books fetched again (*Update existing*, the daily archive.org
  sync, a folder ingested again) send their page text only when it changed
- Fewer, bigger tasks: 25 books per send instead of 10; Background Jobs asks the engine how it
  is doing at most every 15 seconds; finished tasks are forgotten every night instead of weekly
- Operations guide: *The search engine is always busy*, how to read its CPU and how to cap it

## 0.38.0 (2026-10-17): Giving back to the authorities

- **Authorities → Give back**: what the library learned while matching its authors, for
  Wikidata: people's names as the library's books print them, in their scripts (a label where
  Wikidata has none in that language, else another name), and *author* links (P50, *stated as*
  the printed name, citing the book's page) on the library's book items on Wikidata. **Download
  QuickStatements** for a Wikidata editor to review and run, or **Send to Wikidata** through
  the library's Wikidata Push Target (a dry-run target only counts). Nothing on Wikidata is
  changed or removed
- Books pushed to Wikidata link matched authors as people (P50) from the start, with the name as
  printed; unmatched authors stay as text (P2093)
- **Download for SACO**: subjects with no Library of Congress heading, with how many books use
  each and example titles, for libraries proposing new headings through SACO

## 0.37.0 (2026-10-16): The cataloguer's review queue; Settings by use

- **Desk → Review Queue**: books whose records need a person's eye, the most important questions
  first: a year before printing or in the future, no year, no language or one that doesn't match
  the title's script (a Kannada title catalogued as English), authors that aren't names
  (*Unknown*, *Anon.*), titles that are file names or the identifier, no subjects, and possible
  duplicates (same title, first author and year). Correct the title, year or language right on
  the page (kept through re-ingest), answer **This is right**, or for a duplicate **Hide this
  copy** / **Not a duplicate**. Every book is checked each night (**Scan now** at once); a record
  corrected anywhere leaves the queue as soon as it is saved
- **Settings in tabs** by who looks after them: Library & Portal, Readers & Access, Catalogue,
  Search, Sharing & Identifiers, Preservation, Server; each says who it is for. The staff guide
  has **Settings by kind of library** (a small library on a laptop, a public research portal, a
  members-only collection, an archive keeping its own copies, a language-technology partner)
- Architecture: **Integrations with external authorities and services**: what Research Desk
  takes from and gives back to the Internet Archive, Wikidata, VIAF, LCSH, DataCite, ARK/N2T,
  Koha, annotation tools, OCR research, reference managers, usage statistics and S3 storage
- Fixed: amber and green text on our Desk pages has enough contrast

## 0.36.0 (2026-10-15): Authority control

- **Desk → Authorities**: authors matched to people on **Wikidata** (and through them
  **VIAF**), subjects to **Library of Congress Subject Headings**. Candidates are found in the
  background (*Find matches*, or nightly in Settings → Authorities), the names with most books
  first, each name searched in every form the catalogue has; they are scored by how alike the
  names are, whether the candidate is a person, and whether their dates fit the books. A
  cataloguer chooses **This one**, **None of these** or **Search again** (other words or a
  Q-number); **Undo** takes a match back
- A match fills in the Wikidata and VIAF identifiers, dates and a description; two catalogue
  names for the same person can be **merged** (each book keeps its name as printed)
- What a match changes: an **(about)** link beside the author on the book's page, to a page with
  their books in the library (and readers' notes about them); MARC 100/700 with `$0` (VIAF) and
  `$1` (Wikidata); matched subjects as LCSH headings (650 `$0`); JSON-LD `sameAs`; DataCite name
  identifiers
- **Accept Near-Certain Matches** (Settings, off by default): one person with the same name,
  dates that fit and no rival close behind is accepted without a person
- Fixed: book pages (and the pages about a person) lost the head's translations and reading
  settings: the language switch and the scripts' Kannada words now reach book pages too

## 0.35.1 (2026-10-13): Oldest books first

- The portal lists books **oldest first** (the library, collections and search), books without
  a date at the end. A search with words still shows the best matches first; readers can choose
  another order in **Sort**, which now shows the order in use
- Settings → Portal: **Default Order** (oldest first, newest first, title A–Z or relevance) and
  **Best Matches First When Searching**
- Fixed: the red buttons on our Desk pages (e.g. *Stop now* on Background Jobs) have enough
  contrast; the accessibility check uses a book whose page opens, and a test no longer leaves
  deleted books in the search index (v0.35.0's checks stopped on those two)
- Fixed (found by the checks on a real archive.org book): Page & text's page image, which
  scrolls for large scans, can be reached and scrolled with the keyboard; the *Log in* link
  beside the notes is underlined

## 0.35.0 (2026-10-13): Reading settings, the text to download, accessibility checks on every change; help pictures from the Desk

- **Reading settings** (**Aa** at the top of every portal page): text size (up to almost one and
  a half times), line spacing, wider letter and word spacing, and colours (high contrast, light
  on dark, sepia). Each reader's browser keeps them, applied before the page is drawn
- **The text to download** on every book with text: an accessible **EPUB 3** (the text's
  language, the printed page numbers as a page list, a table of contents, EPUB Accessibility
  metadata saying how much of the text people checked; valid by W3C EPUBCheck) and **plain
  text**, with proofread pages in their corrected form. For reading apps, screen readers,
  braille displays and large print
- **Accessibility checks in CI**: `scripts/a11y_check.py` runs axe-core (WCAG 2.2 A and AA) on the
  running portal at desktop and phone width, in each reading colour, and on our Desk pages; a
  serious or critical problem stops the release. Run it against any install the same way
- Fixed what the checks found: links inside text are underlined (not told apart by colour
  alone), the help's page lists have room to tap, the "Built on Frappe" footer line and the red
  warnings on Background Jobs have enough contrast
- **Help pictures from the Desk**: Server → **Retake help pictures** takes the help's
  screenshots from this library (its name, logo and books) and the help shows them at once; kept
  in the site's files across upgrades. `./resdesk.sh screenshots` no longer needs Playwright on
  the server: it uses Playwright's Docker image (`--site` for the library's help)

## 0.34.0 (2026-10-12): The portal in Kannada and other languages

- **Portal languages**: Settings → Portal → Portal Languages (`kn`, `hi`, `ta`… one a line). A
  language switch appears at the top of every portal page; visitors keep their choice (a
  cookie), logged-in readers' accounts follow it, and a browser set to an offered language gets
  it the first time
- **Portal Translations** (Research Desk → Setup): every phrase readers see, where it is used,
  and a column for each language; type a translation and it is saved; only the phrases still to
  translate on request, and how many are left per language. **Download spreadsheet** to
  translate offline and **Upload spreadsheet** to bring it back. Translations are Frappe
  Translation records (kept in backups, served by Frappe); phrases keep their `{0}` places
- The portal's scripts (search, the book page, Page & text, notes, proofreading, read aloud)
  now show their words in the reader's language, like the pages around them
- The library's own words are translatable too: its name and tagline, the About page, and the
  titles and descriptions of collections

## 0.33.2 (2026-10-11): Updates reach readers' browsers

- **Updates were not reaching browsers**: Frappe's web server lets browsers keep the app's CSS and
  JavaScript for a year, and their addresses never changed, so after an update phones kept the
  old files (text search results still squeezed to the left after 0.33.1). Every portal and Desk
  file of the app now carries the version in its address (`resdesk.css?v=0.33.2`), so each
  release is fetched fresh
- Text search results (page hits) take the full width whatever the screen size, also if an older
  stylesheet is still in use

## 0.33.1 (2026-10-10): Text search on phones

- Search inside the text on a phone: each matching page's title and words were squeezed into the
  narrow thumbnail column on the left (page hits have no thumbnail); they now take the full width
- Book thumbnails on phones are the intended size (56 px)

## 0.33.0 (2026-10-09): The first pass on every worker; workers and upload size in the Desk

- **Parallel first pass**: in the background, cataloguing from archive.org's search records or a
  metadata file is split into parts of 500 books that run on every queue worker at once, queued
  ahead of the batches (each part logs one line); paused or stopped, waiting parts are dropped
  and their books come in through their batches
- **In the Desk, Settings → Machine Resources**:
  - **Parallel Workers** (1 to 16): how many batches and first-pass parts run at once; saving
    applies it through the updater helper, or shows the command to run without one
  - **Largest Upload (MB)**, default 100 (up to 1000): metadata files, spreadsheets; it sets
    Frappe's Max File Size, and the web proxies now let up to 1 GB through (compose.yaml,
    docker/proxy, scripts/https.sh)
- **Long identifier lists** (tens of thousands): the list is taken as the run's books instead of
  one archive.org search (which failed with "Data too long for column 'query'" and would be
  refused by archive.org anyway); catalogue records are fetched 100 identifiers a request for the
  first pass; Check Count counts the list; lists are not kept in step with archive.org
- docs: more workers for more books at once

## 0.32.0 (2026-10-09): Ingest from a metadata file

- **Import a metadata file** to build a catalogue without asking archive.org book by book: an
  ingest profile's *Choose By* = *Metadata File* takes an uploaded file or one in the library
  folder (`./resdesk.sh ingest --metadata-file /library-source/sok.jsonl.gz`)
- Reads JSON Lines from `ia search` and `ia metadata` (or a JSON array), CSV/TSV with an
  `identifier` column (IA's `subject[0]` columns joined), plain identifier lists; gzip or not;
  unreadable lines counted and left out; the last record of a book wins
- Full `ia metadata` records (with file lists) are catalogued completely: no request at all when
  page text isn't wanted; search records get their details (and text) in the background
- Count shows how many records a file holds; such profiles are never "kept in step"
- docs (how to make the file with the `ia` tool), tests

## 0.31.0 (2026-10-08): Accessibility, first pass

From an accessibility study of the portal (axe-core against WCAG 2.2 AA, a code review and a
keyboard-only run; the findings, standards and plan are in docs/accessibility.md):

- **Indian languages for screen readers**: titles, page text, quotes and search results carry
  their language (BCP 47: `kn`, `hi`, `ta`…; the catalogue's `kan` was not understood), worked
  out from the script, so screen readers use the right voice
- **Read aloud** in Page & text, with the device's voice for the book's language (Web Speech API)
- **Without a mouse**: *Skip to content* on every portal page; *Add a note* (on the whole page or
  on words typed in, found in the page text); words selected with the keyboard offer the note
  bar; proofreading *Add a zone*, moved and resized with the arrow keys
- Focus ring on everything, one main landmark per page, labels on every menu and field, headings
  in order, result counts and progress announced, badge contrast, less motion when asked,
  Windows high-contrast colours
- schema.org accessibility metadata on every book page (access modes, features, summary)
- An accessibility page (help, for readers) that is also the library's accessibility statement
- 0.30 fixes: Docker images build on the new frappe/base (no `frappe` group); the bulk listing
  falls back on any failure; a Link note to Wikidata names its item

## 0.30.0 (2026-10-08): Sharing the loop, and a catalogue in minutes

- **Catalogue first, details later**: an archive.org ingest asks archive.org's search for every
  matching book with its catalogue fields, 5,000 books a request (as `ia search -f` does), and
  catalogues and indexes them all straight away, so a whole collection is on the portal in
  minutes; each book's full record and page text follow in the background (*Details Still
  Coming*). Falls back to the core fields, then to book-by-book, if archive.org refuses fields.
  On by default (profile → *Catalogue First, Details Later*)
- **Collections page**: every collection on one page, each main collection with its
  sub-collections under it, jump links at the top
- **Ground truth**: proofread pages with their images (and each part a proofreader drew) as an
  open set for training and testing OCR: zip with `.gt.txt` texts, manifest with checksums,
  Frictionless Data Package. Licence chosen in Settings (CC0, CC BY, CC BY-SA); without one,
  sets are for the library's own use only. Sets on the portal at `/library/ground-truth`
- **Notes as data**: a note can say what it is about (a Wikidata item, searched as you type, in
  any script); public notes list their pages on `/library/entity/Q…` and `/library/tag/…`, and
  their names and tags are searched with the book; Q-numbers in exports and W3C bodies
- **W3C Web Annotation Protocol**: other annotation tools read a book's notes (paged
  AnnotationCollection) and add, change or delete their own (ETags, If-Match); discovery link on
  each book page
- **DOIs (DataCite)**, optional: books of collections marked *Give DOIs* get DOIs pointing at
  their permanent link, sent again when their metadata changes; test system first; DOIs in
  every citation format, Zotero tags, Dublin Core, MODS, OAI-PMH and JSON-LD; deleted books'
  DOIs lead to their tombstone; a *DOIs* line on the Server page
- docs, API, tours, tests

## 0.29.0 (2026-10-07): OCR in several languages

- Pages are read with several Tesseract models at once (e.g. `kan+san+eng`, the main language
  first): the book's language, the languages named in its language label ("Kannada and
  English"), and English, which most books carry somewhere
- **OCR Languages** on the book's form overrides the list (codes or names: `kan, san, eng`)
- Proofread mode: **Read with** checkboxes for the page, and a language of its own for each part
  (a Sanskrit verse, an English footnote); Re-OCR this book: choose the languages for the run
- Fixed: books catalogued as multiple languages (`mul`) were read in English only
- Server → Requirements counts the models these languages need
- API: `reocr.languages`; `ocr_page`, `enqueue_book` take `languages`

## 0.28.1 (2026-10-07): OCR languages for Docker installs

- Docker upgrades already install Tesseract with its language models in the image; the models
  are now chosen with `OCR_LANGS` in `.env` (the upgrade rebuilds only that layer), and Server →
  Requirements gives the exact value to set when the catalogue has a language the image lacks
- CI checks that the image really reads Kannada

## 0.28.0 (2026-10-07): what the server has, and installing what is missing

- **Requirements** on the Server page: every tool Research Desk uses, found or missing, with its
  version, what it is for and how to fix it: Python, Frappe, MariaDB, Redis, the updater helper,
  git and uv (native), Meilisearch (1.11+ for Latin-letter search and OR), Pillow, Tesseract and a
  language model for each language in the catalogue (with its number of books), the preservation
  folder, boto3 and the second copy's folder or bucket, archive.org and disk space
- **Install from the Desk** on native installs, through the updater helper: Python packages, or
  Tesseract with its language models (Homebrew; apt when sudo needs no password, else the command
  to run). Docker: tools come with the image, so the fix is Upgrade
- One *Requirements* line in Health (and its alerts); `./resdesk.sh requirements [install
  python|ocr]` on the server

## 0.27.0 (2026-10-07): search in Latin letters, phrases and OR

- **Type it as you would write it**: `kanakadasa` finds ಕನಕದಾಸ, `vachana` ವಚನ, `karnataka
  sangeeta` ಕರ್ನಾಟಕ ಸಂಗೀತ, `dharma` धर्म. Likely spellings in the scripts of the library's
  languages (Kannada, Devanagari, Tamil, Telugu, Malayalam, Bengali, Gujarati, Gurmukhi, Oriya)
  are worked out (vowel length, dental or retroflex, anusvara, ṛ, y as ai…), the ones the
  catalogue really holds are kept (a quick probe, cached), and searched together with what was
  typed. *Also searched: ಕನಕದಾಸ* under the count; in *Inside the text* and *Search inside this
  book* too. IAST is read exactly. Settings → Find Indic Spellings to switch it off
- **Phrases, OR and leaving words out**: `"karnataka sangeeta"`, `purandara OR vachana`,
  `vachana -basavanna`, combined as you like

## 0.26.0 (2026-10-07): a second copy, repair, serving from our copy, BagIt

- **A second copy** of every preserved book (Settings → Preservation → Second Copy): another
  folder (a disk, a NAS, a partner's storage mounted here) or an **S3-compatible** bucket (AWS,
  Wasabi, Backblaze B2, MinIO…). Same OCFL objects at the same paths; made right after the first
  copy and nightly for any behind; only new files travel. A book's **Copies** says *2 of 2 verified*
- **Automatic repair**: the nightly checks look at both copies; when one fails and the other is
  good, the bad one is rebuilt from the good one, checked before it replaces anything, and recorded
- **Serving from our copy**: when archive.org stops serving a book we hold, keep it on the portal
  with its PDF from our copy, book by book (form → Serve From Our Copy) or always (Settings);
  off by default, since archive.org often darkens books for rights reasons
- **BagIt exports** (RFC 8493, validated with the Library of Congress's bagit-python): a book at
  once, or a collection's preserved books in the background; listed under Settings →
  Preservation → BagIt Exports and kept two weeks
- New preservation events: Access from copy, Export; the Server page counts second copies

## 0.25.0 (2026-10-06): people, usage and the library at a glance

- **People & Roles** in the Desk: each role with its people; tick to give or take a role; invite
  people by email with their roles; switch accounts off and on; approve or reject sign-ups. Only
  a System Manager grants System Manager, and nobody can lock themselves out
- **Your library today** on the Research Desk workspace: books, pages, search backlog, OCR
  quality, readers, logins this week and month, sign-ups, proofreaders, notes, reviews, OCR error
  reports, pages proofread, preservation, and portal use; each number opens where to act on it
- **Usage statistics** (Settings): Built-in (on this server, Frappe's page-view log), PostHog,
  Plausible or Umami; portal pages only, cookieless, no personal data; named events for search,
  readers, citations, notes and proofreading
- Help and tours for the new page; architecture, comparison and roadmap shared with partners

## 0.24.1 (2026-10-06): each page's text with its own image, a wider reader, one Cite

- Fixed: in Page & text, a page's text could sit next to the following page's image. archive.org's
  OCR counts every leaf scanned (a colour card, a blank cover…), its page images only the pages the
  book shows: the text is now matched to its image with the book's scan data (scandata.xml), for
  archive.org books and IA-style folders. Books already in the catalogue are put right the first
  time their pages are opened, and the rest in the background (one archive.org request a book;
  their search pages and readers' notes move with their text)
- **The reader takes the page's whole width**; the book's details and description are under it
  (**Details ↓** at the top)
- **One Cite window** for the book and the page (*This book* / *This page*), from **Cite** at the
  top or **Cite this page** in Page & text: every format, Copy, Copy link, Download
- On-screen guide: tours of Annotations, Research Groups and Page Texts, and a getting-started
  step for readers' notes and proofreading
- Desk Help: space between its menu and the Desk sidebar

## 0.24.0 (2026-10-05): proofreading and re-OCR, part by part

- **Proofread** in Page & text: the page text becomes an editor beside its image; **Save as
  proofread**, **Validate** (a second person, text unchanged), and a **History** of every version
  with **Make current**. Corrected pages are what readers see, search finds and citations quote,
  and re-ingesting a book never undoes them
- **Read a page again, part by part**: draw as many zones as the page has (columns, headings,
  side notes, footnotes), order them, skip pictures, or start from a layout (*Two columns*,
  *Three columns*, *Heading and two columns*). Each zone is read on its own with Tesseract and the
  book's language model, so columns no longer run into each other
- **Re-OCR whole books** in the background (book form, or Items → *Re-OCR the worst books*): the
  new text is kept only where it scores clearly better, and pages people proofread are never
  replaced
- **Proofreading work list** (`/library/proofread`): OCR error reports to correct, pages to
  validate, the books with the poorest OCR; by language
- New **ResDesk Proofreader** role (portal only), **Page Texts** in the Desk, and Tesseract with
  Indic language models in the Docker image (and the native installer)
- Every pure test file now runs in CI

## 0.23.0 (2026-10-05): notes on the pages

- **Notes in Page & text** for logged-in readers: select words to **Highlight**, **Comment**,
  **Tag**, ask a **Question**, **Link** (e.g. to Wikidata) or report an **OCR error**; or **Mark a
  region** of the page image. Shown as coloured marks and boxes, listed under the page, hidden
  with *Show notes*
- **Who can see a note**: only its author, a **research group** (made by staff in the Desk, with
  its members), or everyone after a manager **approves** it (Annotations → Review)
- **Notes stay with their words**: kept by position and by quote (W3C), so a note finds its words
  again after the page text is corrected; one whose words are gone says so
- **My notes** (`/library/notes`): search your notes and your groups', open them at their page,
  and **export** them with page citations as Markdown, a spreadsheet or W3C Web Annotations
- **OCR error** reports always reach the managers: the start of proofreading (0.24)
- A book's approved public notes are published as a W3C AnnotationPage for other tools
- Fixed on the portal: the `hidden` attribute could be overridden by other styles

## 0.22.0 (2026-10-05): Page & text, next to the book reader

- **Page & text**, a second reader on every book page beside the book reader (archive.org's,
  unchanged and still the first one shown): each page image next to the text read from it,
  with its printed page number. Arrows, ← → keys or a page number to move; search inside the
  book opens its hits here, with the words marked, while it is showing
- **Copy page link**: a link that opens the book at that page in Page & text (`?page=…&view=text`;
  a page's ARK `…/n41` leads there too once ARKs are on)
- **Cite this page** in APA, MLA, Chicago, BibTeX, RIS and CSL-JSON: *p. 42*, or *leaf 7* when no
  number is printed, linking to the page (BibTeX `pages`, RIS `SP`, CSL-JSON `page`)
- **Open in book reader** switches back at the same page
- It is the ground the next releases build on: annotations (0.23) and proofreading (0.24)

## 0.21.2 (2026-10-05): OCR quality you can see

- **OCR Quality is a column of the Items list**, and Background Jobs → Machine shows how many books
  are scored, with *Score now* and *Worst first*
- **Fixed: scoring the books already in the catalogue stalled.** It queued a job per 200 books at
  once (about 440 for 88,000 books), which the job queue refuses past its limit. It is now one job
  that works through them all and queues itself again. It starts with this upgrade
- Books whose page text isn't kept on the server are marked (−1 low-quality pages) instead of
  being tried again every day; they are scored when next indexed

## 0.21.1 (2026-10-05): Books first by itself

- **Books first happens by itself** when a new book has waited more than 15 minutes in the search
  engine behind page text (at most every 30 minutes): the page text is moved back and sent again
  later, and new books reach the portal first. Settings → Machine Resources → *Books First
  Automatically* (on by default); the Search queue card shows when it last did

## 0.21.0 (2026-10-05): the search queue, under control

- **Background Jobs → Search queue** shows what waits in the search engine (book records and page
  text separately), how many tasks a minute it gets through, how long it has to go, failures,
  page text held back and the size of its task history
- **Books first**: cancels the page text waiting in the search engine, so the book records queued
  behind it are listed next: new books reach the portal within minutes instead of after hours of
  page text. The page text is sent again in the background, from the text kept on the server, at
  the pace the engine keeps up with. Nothing is lost
- **Hold page text / Resume page text**: books keep being catalogued and listed while their page
  text waits; resuming sends it
- **Clear finished tasks**, and weekly by itself: the search engine's record of finished tasks no
  longer grows without end
- **Fixed: cancelling search-engine work lost books.** *Cancel pending indexing* (and *Stop
  everything* with search) cancelled every waiting task outright, book records included, leaving
  books in the catalogue that never reached the portal. Cancelling now keeps track of what it
  cancels: page text is sent again, book records count as not sent (*Send them*)
- **Fixed: books already in the catalogue were never given an OCR quality** (0.20 looked for
  empty scores, but the database keeps them at 0). They are scored after this upgrade; 0 now
  means *not scored yet*

## 0.20.0 (2026-10-05): permanent links, preservation copies, OCR quality, search indexing that moves

- **A permanent link for every book (ARK), switched on when the library is ready.** Settings →
  Persistent Identifiers: enter the NAAN the ARK Alliance gives the library and tick *Give Books
  ARKs*. Every book then gets an ARK (those already here in the background), shown as *Permanent
  link* on its page and used by citations, exports, OAI-PMH and pushes. The portal resolves ARKs
  itself (`/ark:/<naan>/<name>`, `/n42` for a page, `?info` for a short record). Until it is on,
  nothing is minted or shown. Once on, the NAAN can't be changed, and a deleted book leaves a
  **tombstone**, so its link never ends in "page not found"
- **The library's own copies of its books.** Settings → Preservation: a folder, which books (by
  collection or all), page images or not, a size budget. Each book is kept as an **OCFL** object
  (an open standard: plain files and a checksum inventory, readable without Research Desk), each
  file checked against archive.org's md5 as it arrives, a new version only when a file changed.
  Every night a share of the copies is **checked against their checksums**; a failure marks the
  book, is recorded as a **Preservation Event** and alerts on the Server page. In Docker the
  folder is `/preservation` (a volume, or `PRESERVATION_DIR` for a disk or NAS)
- **OCR quality for every book**, 0 to 100 with its low-quality pages, from the text itself
  (broken Indic words, mixed scripts, stray symbols): sort the Items list by it to find the books
  that most need better OCR. Books are scored as they are indexed, and those already here in the
  background from the page text kept on the server
- **When search indexing doesn't move.** The search engine takes at most 50 waiting tasks per
  batch (`MEILI_MAX_BATCHED_TASKS`): before, it could take on a batch too big for its memory,
  run out, restart and start the same batch again, so the queue never moved. Workers hold back
  while more than 300 tasks wait, so ingesting goes at the pace indexing can keep up with.
  Background Jobs → Machine shows what the engine is working on (since when, how far), the oldest
  waiting task and the last failure, with *Restart search engine* when it is stuck; the Server
  page turns *Search indexing* red (and alerts) when tasks wait and nothing is worked on
- New help page: *Permanent links, preservation & OCR quality*; Operations → *Search indexing is stuck*

## 0.19.1 (2026-10-05): Pause, Stop and the jobs list work again; failed runs retry by themselves

- **Fixed: Pause (and Stop, and the jobs list) failed with "signal only works in main thread of
  the main interpreter".** Listing the running jobs made RQ clean up its started registry, which
  runs the failure callbacks of dead jobs with a SIGALRM timer, and that only works in a main
  thread, not in a web request. Listing now only reads; the 10-minute watcher (a worker's main
  thread) does the clean-up
- **Failed work is tried again by itself.** A run that ends *Completed with Errors* or *Failed*
  retries 15 minutes later, up to twice, taking only the books that failed; after that it waits
  for **Retry**. (Runs that lose their workers already carried on by themselves since 0.19.0)

## 0.19.0 (2026-10-05): the portal book count, worker priority, the guide

- **The portal's book total no longer stops at 10,000.** The count under the search box comes
  from the search engine, which only counted that far, so with more than 10,000 books it stayed at
  10,000 however many were ingested. The books index now counts them all (an upgrade patch applies
  it); page-text searches show *10,000+ matching pages*
- **New books reach the search sooner.** Each book used to send its own few small tasks, and the
  page text of earlier books queued in front of the next book itself. A batch now sends all its
  books in one task first, then the page text in a few big ones; Kannada, Hindi and Tamil text is
  sent as itself instead of `\uXXXX` escapes. Books that never got there are listed on
  Background Jobs → Machine with a **Send them** button
- **Worker priority can be changed live** by an admin (Background Jobs → Machine → Worker
  priority, or Settings): each worker applies it between books, no restart. Docker workers may
  also be made *less* nice (`ulimits: nice`). Quick jobs are now taken before long ingest batches
- **The getting-started guide can be brought back**: hiding it leaves a *Show the guide again*
  line on the workspace, keeping what was ticked
- **Fixed: runs that lost their workers never carried on.** Two schedules shared the same
  `*/10 * * * *` key in `hooks.py`, so the Server page's watcher replaced the job that carries
  interrupted runs on (a check now guards against it)
- **Releases tag themselves**: a `release.yml` workflow tags and publishes the version on `main`
  when it has no `v*` tag yet (installs find releases by tag), and starts the image build
- Faster: the home page's book and collection counts are worked out once a minute rather than on
  every view; the page-text cache is compressed at a lighter level (3x quicker to write)

## 0.18.0 (2026-10-04): big ingests that don't stall or do work twice

- **A big run no longer stalls.** Every batch of a run used to go into the queue at once; a
  run of 35,000 books (700 batches) hit Frappe's limit of queued jobs ("Too many queued
  background jobs"), so the batches past the limit were never queued: the run sat at the
  same count with nothing left to do it, and the other runs' jobs waited behind hundreds of
  batches. Batches now wait on the run and go into the queue a few at a time (twice the
  number of workers), one more each time one finishes
- **Books already done aren't fetched again.** A batch skips a book that any run brought in
  since this run started, and a run that only takes new books skips those another run added
  meanwhile. *Carry On* and *Try Again* list the books again and take only those not done yet
- **One run per profile at a time.** Starting a profile that already has a run going (or
  paused) is refused, with the run's name: two would fetch the same books twice
- **Runs that lose their workers carry on by themselves.** Every 10 minutes, a run none of
  whose batches is queued, running or held any more (after an upgrade, a restart or not
  enough memory) is marked *Interrupted* and carried on, skipping what is done (up to three
  times; after that it waits for *Carry On*). Runs with no progress for two hours are still
  marked *Interrupted*
- **Books left out at the book limit are shown on the run** (*New Books Left Out*), with a
  red note and the way out: raise the limit in Settings → Machine Resources, then *Carry On*
  brings them in
- Parallel workers that bump into each other on the same author, subject or collection try a
  book up to five times (was three), waiting a little longer each time

## 0.17.1 (2026-10-03): trying failed ingests again

- **Failed ingest work can be tried again, in the same run.** On the run: **Retry Failed
  Books** (Completed with Errors: exactly the books that failed), **Carry On** (Interrupted:
  batches cut off by a restart go back in the queue, failed books are taken again; Cancelled:
  the books are listed again) and **Try Again** (Failed while listing the books). The same
  next to each recent run on Background Jobs. Runs now remember which books failed; older
  runs are read back from their logs
- **The Server page's Failed jobs list works**: it looked for failed jobs under the wrong queue
  names, so it was always empty (and the health check never counted them). Each failed job
  has **Retry**, with **Retry all** and **Clear the list**; ingest batches go back into their
  run
- Runs marked *Interrupted* or *Cancelled* show those words properly in the Desk (they were
  missing from the status list)

## 0.17.0 (2026-10-02): advice before installing

- **`./install.sh --check`** (`scripts/preflight.sh`) looks at the machine and advises how best
  to install, changing nothing: memory, disk and CPUs; whether Docker is installed, running and
  usable, with Compose v2 and enough memory; Coolify; what has ports 80 and 443 (nginx,
  Apache, Caddy, Traefik, a container, Research Desk's own proxy) and so how HTTPS will work;
  the portal's port; an existing MySQL/MariaDB (prefer Docker then); the network to GitHub,
  archive.org and Docker Hub; with `--domain`, whether the name points at the machine; an
  earlier install. The installer runs it first on a new install and shows what needs
  attention, and asks before going ahead on a Coolify server

## 0.16.1 (2026-10-02): the logo on the help pages, and SOK

- **The help pages carry the library's logo**, on the portal (for readers) and in the Desk (for
  staff): the one set in Settings → Logo & Branding, or else the Servants of Knowledge logo
  (Ganesha reading), which now ships with Research Desk (`public/images/sok-logo.png`). The
  documentation on GitHub carries it too, and every picture in the guides was taken again with
  it, showing the About page and the library at `/`
- **SOK, not SoK**, everywhere: the default portal name *SOK Research Desk*, the starter
  profiles (*SOK Kannada sample*, *SOK English sample*), the guides, and the name Research
  Desk gives itself to archive.org and in MARC records (`SOK-ResDesk`). Upgrades rename the
  portal and the starter profiles where they still have the old spelling
- **`scripts/publish.sh`** puts the newest release on GitHub's `main` branch, so a fresh
  `git clone` always gets the current version (`main` had stayed at 0.4.0 while only the tags
  were pushed, because the folder was on a release tag rather than on `main`)
- The *About Page* link in the workspace and *Open Portal* going to `/` now reach existing
  installs (the workspace file's date had gone backwards in 0.15.0, so upgrades skipped it)

## 0.16.0 (2026-10-02): the library at /

- **The library's search page is the site's front page, `/`**, for everyone, logged-in staff
  included (Frappe used to show them their role's home page there). Every link to it (the top
  bar, crumbs, author, language and subject links, reading-list share links, the About page's
  button, Open Portal in the Desk) now says `/`, and searches are `/?q=…`. `/library` and
  `/library?q=…` lead to `/`, so links already shared keep working. Book pages stay at
  `/library/item/…`, the addresses in citations
- With the About page as the front page (Website Settings → Home Page = `about`), the search
  page moves to `/library` and all links follow

## 0.15.0 (2026-10-01): an About page

- **An introduction to the library at `/about`**, edited in the Desk (Research Desk → About
  Page): a headline and introduction, live numbers (books, pages of searchable text,
  collections, languages), a button to `/library`, numbered steps on how to use it, highlight
  cards, featured collections and a free-form part for anything else. It has a link in the
  portal's top bar (with your label), and switching it off hides both. New installs and
  upgrades start with a ready-made page to change

## 0.14.0 (2026-10-01): HTTPS from Let's Encrypt, and the portal's address

- **HTTPS is part of the installation**: `./install.sh --domain library.example.org` (or giving
  the name when the installer asks for the web address) sets the portal's address and gets a
  free Let's Encrypt certificate. `./resdesk.sh https on DOMAIN` does it later: nginx on ports
  80 and 443 in front of the portal, certbot renewing the certificate by itself, HTTP
  redirected to HTTPS, and the portal's own port kept to the server. `https status`, `renew`,
  `off`. The containers live in `compose.https.yaml`, added only when HTTPS is on, so Coolify
  never starts them
- **Works with the server's own nginx**: when nginx already has ports 80 and 443 (other sites
  on the server), and on every native install on Linux, `https on` adds a site for Research
  Desk to that nginx and uses the server's certbot (`--nginx`), leaving the other sites alone.
  Before, native installs ignored nginx entirely, and realtime updates (progress bars, live
  lists) didn't reach browsers; the nginx site now routes them to Frappe's socket.io server
- **`./resdesk.sh url`** shows the portal's address everywhere it is kept, and
  `./resdesk.sh url https://NEW` changes it in one go (`.env`, the site's `host_name`, Settings
  → Public Base URL), with no restart. With HTTPS on, a new name gets its own certificate
  while the old one keeps working until it does
- Changing the address no longer waits for the search engine (it could take a minute while
  books were being indexed)

## 0.13.0 (2026-10-01): Coolify

- **Deploys on Coolify**: `WORKERS_PER_CONTAINER` runs several background workers inside one
  container (a Frappe worker pool). Coolify names every container, so it can't run copies of
  the worker container and stopped with *container name must be unique*; set
  `QUEUE_WORKERS=1` and `WORKERS_PER_CONTAINER` to the workers you want
- **`./resdesk.sh coolify`** moves an install into Coolify: `list` finds Research Desk's
  containers on the server, `import FILE` loads an export into them (the address comes from
  Coolify's `BASE_URL`), `export` makes one, `bench ...` runs a bench command on the site. No
  `.env` needed: it reads the settings from the containers
- Installation guide: Coolify step by step (variables, domain and port, redeploying, what
  doesn't apply there)

## 0.12.1 (2026-10-01): no migrate when nothing needs it

- **Starts, restarts and upgrades skip the database migrate when the code hasn't changed what
  it acts on** (Frappe or Research Desk version, DocTypes and other definitions, patches,
  `hooks.py`, the setup code). Before, every start ran a full `bench migrate` next to the
  running portal and workers. A fingerprint of that code is recorded in the database by each
  migrate; the check takes a fraction of a second. `./resdesk.sh migrate` or
  `FORCE_MIGRATE=1` still migrate on demand
- Migrates no longer queue Frappe's website search index (the portal uses Meilisearch)
- Start-up saves the public address to Settings only when `BASE_URL` changed, instead of on
  every start

## 0.12.0 (2026-10-01): a portal page for every archive.org collection

- **Every archive.org collection your books belong to gets a portal collection**, sub-collections
  included (for Servants of Knowledge: *Karnataka Archaeology*, *Karnataka Tulu Sahitya
  Academy* and the rest), named and described as on archive.org and kept in step as books come
  and go. Sub-collections are shown on their parent's page; the Collections page lists the top
  level. Settings → Collections from archive.org: on by default, a smallest size, and
  collections to skip; archive.org's general groupings never get a page

## 0.11.2 (2026-10-01): quicker upgrades

- **Upgrades reuse Frappe** when it hasn't changed: Frappe and its Python and Node packages are
  built again only when a newer Frappe v16 *release* is out (before, any new commit on Frappe's
  branch did it, 10 minutes or more). On Docker the image is split so that an upgrade of
  Research Desk alone rebuilds a few MB instead of copying the whole 1 GB Frappe bench again
  (about a minute instead of several, and 1 GB less disk each time). Native upgrades skip
  reinstalling packages and rebuild only Research Desk's assets when Frappe didn't change
- **Portal collections for archive.org profiles** appear straight after upgrading and as soon
  as *Portal Collection for It* is ticked, instead of only after the profile's next run

## 0.11.1 (2026-10-01): moving from a Mac

- `./resdesk.sh move-to` works with the bash that comes with macOS (it stopped with
  "HOST…: unbound variable"); a test keeps the scripts that way
- README and guides cover keeping in step with archive.org, the book limit and the Server page

## 0.11.0 (2026-10-02): look after the server from the Desk

- **Server page** in the Desk (Research Desk → Server): Research Desk and Frappe versions and
  whether a newer release is out, with its release notes; the health of every part (database,
  cache, workers, scheduler, search engine, disk, backups, errors); backups; recent errors,
  failed jobs and log files; alerts; resources
- **Upgrade from the Desk** with the optional **updater helper** (`./resdesk.sh updater on`):
  a System Manager upgrades to the latest release or goes back to an earlier one, restarts a
  part (portal, workers, scheduler, search engine or everything), applies a resource preset,
  backs up on the server and reads each part's logs, and watches the output live. The helper
  runs only those commands (`./upgrade.sh`, `./resdesk.sh`, `docker compose restart/logs`),
  with checked arguments and a secret token; it is off unless turned on, and Settings can
  switch the Desk buttons off. Every request is kept as an RD Server Task with its log
- **Automatic backups**: every night by default (Settings → Server & Updates: daily, weekly or
  off, how many to keep, with or without uploaded files); make, list, download and delete
  backups on the Server page
- **Alerts** to managers when a part stops working (and when it recovers), the disk is nearly
  full, a backup or upgrade fails, or a new release is out: Desk notifications, email and a
  webhook (Slack, Mattermost, Discord). `sok_resdesk.server.ping` for uptime monitors
- **Book limit**: how many books this machine can hold, worked out from its CPUs, memory and
  free disk (counted in pages, so thick books use more), or a number chosen in Settings, or no
  limit. At the limit, ingests keep updating existing books but add no new ones; managers get an
  alert at 90% and at 100%; the Server page and Check Count show the room left
- **Keep in step with archive.org**: after its first run, a profile brings in the books added
  to its archive.org collection (or search) since the last run, refreshes the ones that changed
  and unpublishes the ones taken out or made dark (they come back if they return), daily or on
  its schedule. It asks archive.org only for what changed. If many books seem to vanish at once,
  nothing is unpublished and managers are alerted. On by default; existing profiles start from
  their last completed run. **Sync with archive.org** on the profile does it now
- **Portal collections that mirror archive.org**: a profile for an archive.org collection keeps a
  portal collection of the same name (title and description from archive.org) with exactly its
  books
- Daily **update check** for new Research Desk releases and Frappe patches
- Upgrades on Docker now really bring Frappe's newest v16 patch release (the Frappe part of the
  image is rebuilt when a new patch is out; `--no-frappe` keeps it). The first upgrade to
  0.11 rebuilds it, which takes 10 minutes or more
- `./upgrade.sh` runs from a copy of itself (it replaces its own file), keeps going when
  GitHub can't be reached, and says so when going back to an earlier release
- Upgrades no longer fail when the workers write to Settings at the moment the search-engine
  status is saved (MariaDB "Record has changed", error 1020): it retries, and saving the public
  address after migrating can't stop an upgrade any more
- Collection rules left behind by a deleted collection no longer stop new books from coming in
- Book folders and logs are no longer sent to Docker when the image is built
- `COMPOSE_PROFILES` keeps both the monitor and the updater when either is turned on or off

## 0.10.1 (2026-09-30): gentler workers by default, more tests, formatted code

- Background workers now run at the **lowest priority (nice 19) by default** on every preset, and
  that is the level they really get: Frappe's own +10 for workers no longer adds on top. To let
  them work harder, `./resdesk.sh resources set WORKER_NICE=10` (0 = normal). `WORKER_NICE`
  replaces `QUEUE_NICE`, which is no longer used
- More integration tests (`tests/test_operations.py`): pushing, dry runs, pause and resume,
  cancel, Pause All, quiet hours, the getting-started checklist, resource presets and portable
  folder paths. CI also checks the worker priority and moves the install (export, import back)
- Code formatted with `ruff format`, checked in CI
- Errors while pausing or cancelling a queued push are written to the Error Log instead of being
  hidden

## 0.10.0 (2026-09-30): keep the machine usable, move in one file, logo in the Desk

- **Resource presets**: `./resdesk.sh resources light|standard|server` caps the background
  workers, the search engine and the database (CPU, memory, number of parallel jobs,
  search-indexing threads and memory, database cache); `./resdesk.sh resources set KEY=VALUE`
  fine-tunes one cap; `./resdesk.sh resources` shows the caps and what each part uses now
- Background workers run at **low CPU and disk priority**, so the portal and Desk stay quick
- **Quiet hours** (Settings → Machine Resources): pause all background work between set times
  (optionally weekdays only) and carry on afterwards
- **Background Jobs → Machine**: CPU load, memory, disk, search-index size, the caps in force,
  quiet hours, and choosing a preset; CPU and memory per part with the optional read-only
  monitor (`./resdesk.sh resources monitor on`)
- **Moving**: `./resdesk.sh export` makes one file with the catalogue, users, settings, files,
  page text and the key to saved passwords; `./resdesk.sh import FILE` loads it into a new
  install, Docker or native, and rebuilds search without downloading; `./resdesk.sh move-to
  user@host --with-library` does it all over SSH. Guide: [Moving to another server](docs/moving.md)
- Book folders are stored as `/library-source/…` on every install (a patch converts native
  installs), so catalogues move between servers and between Docker and native;
  `bench resdesk relink-folders` points books at a new folder
- **Logo in the Desk**: the library's icon (or logo) in the Desk sidebar and on the apps screen,
  with a Research Desk mark as the default; a new square **Icon** setting for small places

## 0.9.0 (2026-09-30): help on every screen, and docs that keep up

- **Help inside the app**, made from the same `docs/*.md` files as on GitHub, with pictures:
  - Portal: **Help** in the top bar (`/library/help`) with a new reader guide, searching and citing
  - Desk: **Help** page (`/app/resdesk-help`) with every guide, and a **Help** menu on every
    Research Desk screen that opens the right section
- **Take the tour** on the main forms (ingest profile, collection, book, settings, export,
  spreadsheet import, push target): Frappe form tours, one field at a time
- **Getting-started checklist** at the top of the Research Desk workspace for managers: six steps
  from an empty install to a working portal; steps tick themselves as the library does them
- **First-visit tips** for readers on the portal home page
- New guides: [Using the library](docs/reader-guide.md) and
  [Staff guide: a tour of the Desk](docs/staff-guide.md); every setting and command now has a
  reference in [Operations](docs/operations.md)
- Docs are checked on every change (`sok_resdesk/tests/test_docs.py`, in CI): APIs, DocTypes,
  settings, commands, links, help buttons, tours and pictures must all match the code
- `./resdesk.sh docs` refreshes the generated settings and command reference;
  `./resdesk.sh screenshots` retakes the pictures; `scripts/release.sh X.Y.Z` refuses to tag
  without a changelog entry

## 0.8.0 (2026-09-30): pause and resume background work

- **Pause / Resume** for ingest runs and metadata push runs, on Background Jobs and on each run's
  form. Waiting batches leave the queue, running ones stop after the current book, and the books
  not yet done are kept on the run; Resume carries on with exactly those (nothing twice, nothing
  skipped). A paused scheduled profile doesn't start a second run
- **Pause All / Resume All**: pauses every run, holds every waiting job, pauses schedules and
  makes new jobs wait; Resume All puts everything back, schedules as they were
- **Hold** a single waiting job (re-index batch, export, bulk change) and **Release** or
  **Discard** it later from the new *Held jobs* section
- Background Jobs also lists **metadata pushes in progress** with progress and controls
- Stop Everything now also cancels paused runs and discards held jobs
- `./resdesk.sh jobs --pause-run RUN | --resume-run RUN | --pause-all | --resume-all`

## 0.7.0 (2026-09-30): collections, metadata exports and pushing to other systems

After upgrading, run `./resdesk.sh reindex --background` once so the new Collection and
Document Type filters work in search (the portal keeps working while it runs).

- **Curated collections** (Research Desk → Collections): your own groupings of books, with a
  portal page each (`/library/collection/<address>`), a `/library/collections` listing,
  featured collections on the home page, and an OAI-PMH set `rd:<address>`. Add books from the
  Items list (selected or all matching), from a portal search, on the book form, by spreadsheet,
  or with **rules** (source collection, subject, language, creator, source, profile or document
  type; "is exactly" or "contains") that also catch newly ingested books
- The archive.org collections field is now called **Source Collections**
- **Document Type** per book (Book, Periodical, Article, Thesis, Report, Manuscript, Map,
  Other), guessed at ingest; a search filter, and used for BibTeX/RIS/CSL citation types
- **Keep My Edits**: details corrected by staff (form or spreadsheet) are no longer overwritten
  when a book is re-ingested
- **Metadata exports** (Research Desk → Exports): Spreadsheet (CSV/Excel), JSON, JSON Lines,
  Dublin Core, MODS 3.7, MARCXML, JSON-LD, CSL-JSON, BibTeX, RIS, Internet Archive bulk-upload
  CSV and IA `meta.xml` files; for everything, a collection, a profile, a source collection, a
  search, the Items list filter or selected books; big exports run in the background
- **Spreadsheet import** (Research Desk → Spreadsheet Imports): edit an exported spreadsheet and
  import it back, with a preview of every change and problem before anything is applied; can
  create records for new IDs
- **Push Targets** (Research Desk → Push Targets): send metadata to the **Internet Archive**
  (update your items' metadata), **Koha** (create/update biblios over the REST API, Koha 23.11+),
  **Wikidata** (complete or create edition items, paced for bot rules) or any **webhook**
  (signed JSON). Dry run by default, per-run logs, only changed books are sent, and optional
  automatic pushes when a book is edited
- Background Jobs lists export, import, collection and push jobs; Stop Everything also stops push runs
- New docs page: [Collections, metadata & pushing](docs/collections-and-metadata.md)

## 0.6.0 (2026-09-30): take control of background work

- New Desk page **Background Jobs** (`/app/resdesk-jobs`, on the Research Desk workspace):
  active ingest runs with progress, every queued or running Research Desk job (ingest batches,
  re-index batches, visibility changes), scheduled profiles, search-engine indexing tasks and
  recent runs; refreshes every 5 seconds
- Controls: **Stop** a run (after the current book) or **Stop now**, cancel single jobs,
  **Pause / Resume Schedules**, cancel pending search indexing, and **Stop Everything**
- Stopping a run now also removes its queued batches (before, they still started and exited)
- Re-index batches stop when "Stop Everything" is used; a new rebuild clears that
- *Pause Scheduled Ingests* setting; scheduled profiles don't start while it is on
- `./resdesk.sh jobs` (`--stop RUN`, `--stop-all`, `--now`, `--pause`, `--resume`)

## 0.5.3 (2026-09-30): recover from a full Docker disk

- The configurator recreates `common_site_config.json` when it is empty or damaged (a full
  Docker disk can truncate it, after which every bench command fails)
- Meilisearch upgrades its index files in place (`MEILI_UPGRADE_DB`) when a newer patch
  release of the image is pulled, instead of refusing to start
- `./upgrade.sh` checks Docker's free disk space before building and stops with instructions
  when less than about 6 GB is left

## 0.5.2 (2026-09-30): upgrade fixes

- `./upgrade.sh` no longer waits forever at "Restart and migrate" when the configurator
  container keeps failing (usually Docker out of disk space): it stops after three restarts, or
  after 10 minutes, and shows each container's state, its last log lines and how to free space
- Old image layers from previous builds are removed after each upgrade build, so repeated
  upgrades don't fill Docker's disk. Data volumes are never touched

## 0.5.1 (2026-09-30): upgrade fixes

- `./upgrade.sh` no longer hangs silently at the backup step: the backup needs only the
  database, so it works even when the web containers won't start (it uses a one-off container),
  shows its progress, and stops with the reason and a `--no-backup` hint if it can't finish
- When Docker can't start the containers, or the migration container never starts, the upgrade
  stops within two minutes and prints each container's state and last log lines, instead of
  waiting 15 minutes
- `./resdesk.sh backup` uses the same approach

## 0.5.0 (2026-09-30): members-only books and reader accounts

- Each book has **Who can see it**: *Public*, *Login to read* (find and cite openly; reading,
  search inside and the PDF need a login) or *Login to find* (only logged-in readers know it
  exists). Enforced in portal search, book pages, page search, search inside, local PDFs,
  citations, MARCXML, stats and OAI-PMH
- Site setting for visitors who are not logged in: *Each item's setting*, *Records only*
  (a public catalogue) or *Login required* (an internal library)
- Reader accounts: *Admins add readers*, *Anyone can sign up* or *Sign up, admin approves*
  with a **Reader Requests** queue, bulk approve/reject, manager notifications and emails.
  New role **ResDesk Reader** (portal only); `./resdesk.sh add-reader EMAIL`
- Bulk changes: ticked rows or everything matching a filter in the Desk Items list, every
  result of a portal search (staff bar), a whole ingest profile, or
  `./resdesk.sh access <visibility> --collection/--profile/--language/--ids/--all`.
  Updates the search index in place, no re-index; big batches run in the background
- **Access rules** by collection, subject, language, author, source or profile set the
  visibility of new books; an ingest profile's own setting comes first; **Apply Access Rules**
  updates existing books without touching manual choices. `ingest --visibility` on the CLI
- OAI-PMH shares what guests can find by default, or all published records, or is off
- Upgrade note: existing books become *Public*; nothing needs re-indexing

## 0.4.0 (2026-09-29): native install and upgrades

- `./install.sh --native` (or choose at the prompt): installs MariaDB, Redis, Meilisearch,
  Python 3.14 (uv), Node 24 (nvm) and a Frappe v16 bench linked to the checkout, on macOS
  (Homebrew) or Ubuntu/Debian (apt). Idempotent; tested on a clean Ubuntu 24.04
- Native runtime: gunicorn with static files and default-site routing
  (`sok_resdesk.native_wsgi`), Meilisearch and extra workers in the bench Procfile;
  `./resdesk.sh` start/stop/status/logs/workers/backup/restore/dev/uninstall work natively
- `./upgrade.sh`: check, backup, fetch a release/tag/main, update Frappe patch releases,
  migrate, re-apply index settings, restart, health check, rollback instructions, logs
- The installer asks for the book folder (`LIBRARY_DIR`); `/library-source` maps to it natively
- The Research Desk workspace ships as an app file, so migrations no longer recreate it

## 0.3.0 (2026-09-29): your own folders and servers, logo

- New ingest source **Folder or Server**: IA-style item folders on a local disk, USB/NAS mount
  (`LIBRARY_DIR` → `/library-source`, read-only) or a web server (directory listing or an
  item-list file)
- Page text from `_hocr_searchtext` + page index, `_hocr.html`, `_chocr.html.gz`, `_djvu.xml`,
  or `_djvu.txt` (as numbered sections)
- Each book checked against archive.org: IA reader when it's there, otherwise the book's own PDF
  (streamed with range requests; only PDF and cover are ever served)
- Drop-folder mode: Hourly schedule; new and changed items (by file signature) are ingested,
  unchanged ones skipped
- CLI: `count/ingest --folder`, `--server`, `--manifest`
- **Logo & Branding** in RD Settings: logo on the home page, the portal top bar and the Desk;
  favicon; home-page background image
- Prefix search kept on for page text (Kannada suffixes), more language codes

## 0.2.0 (2026-09-29): scaling and developer mode

- Parallel ingest: runs are planned, split into batches and processed by several queue workers
  (`QUEUE_WORKERS`, `./resdesk.sh workers N`); atomic progress counters; conflict retries;
  Cancel Run; hourly detection of interrupted runs
- `resdesk ingest --background`, `resdesk progress`, `resdesk reindex --background --reset`
- Local compressed page-text cache: re-indexing no longer downloads from archive.org
- Page index tuned for millions of pages (slim documents, byAttribute proximity, no prefix
  search, search cutoff); titles joined from the books index at query time
- Measured scaling guide for 50,000 books (docs/scaling.md)
- Docker developer mode (`./resdesk.sh dev on`): code runs live from the checkout
- Compose project name pinned (`sok-resdesk`), so data volumes are kept whatever the folder is called

## 0.1.0 (2026-09-29): proof of concept

- Frappe v16 app `sok_resdesk` with DocTypes RD Item, RD Creator, RD Subject,
  RD Ingest Profile, RD Ingest Run, RD Settings
- Internet Archive ingest by collection / query / identifier list, with counting, limits,
  scheduling and a command-line interface
- Metadata normalisation for IA records (languages, years, creators, subjects, romanised forms)
- Meilisearch indexes for books and for the OCR text of every page
- Public portal `/library`: faceted search, full-text page search, book pages with the IA reader,
  search inside a book, reading lists
- Citations: BibTeX, BibLaTeX, RIS, CSL-JSON, APA, MLA, Chicago; Highwire tags, JSON-LD, COinS
- OAI-PMH 2.0 provider (oai_dc, marc21) and MARCXML export for Koha
- `install.sh` one-command Docker install, `resdesk.sh` operations CLI, bench dev setup,
  CI running the real installer, multi-arch image publishing
