# Roadmap

## v0.1: proof of concept (done)

- [x] Ingest from the Internet Archive by collection, query or identifier list
- [x] Metadata normalisation (languages, years, creators, subjects, romanised forms)
- [x] Book-level and page-level full-text search with facets (Meilisearch)
- [x] Public portal: search, filters, book page with IA reader, search inside a book
- [x] Citations: BibTeX, BibLaTeX, RIS, CSL-JSON, APA, MLA, Chicago; Zotero/Scholar metadata
- [x] Reading lists: export and share by link
- [x] OAI-PMH 2.0 provider (oai_dc, marc21) and MARCXML export for Koha
- [x] One-command Docker installer, CLI, scheduled ingests, CI running the installer

## v0.2 – v0.4: scale, your own books, easier running (done)

- [x] Parallel ingest across workers, page-text cache, measured to 50,000 books on one server
- [x] Docker developer mode (run code from your checkout)
- [x] Ingest IA-style item folders from disk, NAS or a web server; drop-folder mode with change detection
- [x] Stream local PDFs; check whether each local item already exists on archive.org
- [x] Library logo, favicon and home-page banner from the admin Settings
- [x] Native install (macOS/Homebrew, Ubuntu/Debian) without Docker
- [x] `upgrade.sh`: backup, upgrade to a release or main, migrate, health check, rollback hints

## v0.5: access control (done)

- [x] Public / Login to read / Login to find per book; public catalogue or internal-library modes
- [x] Reader accounts: staff-added, open sign-up or sign-up with approval
- [x] Bulk visibility by selection, filter, portal search, profile, rules and CLI

## v0.6 – v0.7: control, collections and metadata (done)

- [x] Background Jobs page: see, pause, resume and stop ingest and push runs, queued jobs and schedules
- [x] Curated collections (by hand, in bulk, by rules) with portal pages and OAI-PMH sets
- [x] Document types; staff edits kept on re-ingest ("Keep My Edits")
- [x] Metadata exports: spreadsheet, JSON, Dublin Core, MODS, MARCXML, JSON-LD, CSL-JSON, BibTeX, RIS, IA upload files
- [x] Bulk editing by spreadsheet import with preview
- [x] Push metadata to Internet Archive, Koha (REST), Wikidata and webhooks

## v0.8 – v0.11: running a library day to day (done)

- [x] Pause and resume runs, single jobs or everything; quiet hours
- [x] Help on every screen: in-app docs, form tours, a getting-started checklist, reader tips; docs checked against the code in CI
- [x] Resource presets, low-priority workers, one-file moves to another server or between Docker and native
- [x] Server page: versions and new releases, health of every part, nightly backups, logs, alerts (Desk, email, webhook)
- [x] Upgrades, rollbacks and restarts from the Desk through an optional updater helper
- [x] Book limit from the machine's CPUs, memory and disk
- [x] Profiles kept in step with archive.org (new, changed, removed books) and collections that mirror it

## v0.12 – v0.19: easier to install, run and grow (done)

- [x] A portal page for every archive.org collection; the library at `/`; an About page
- [x] HTTPS from Let's Encrypt, the portal's address in one command, Coolify
- [x] Big ingests that don't stall or do work twice; failed books retried by themselves
- [x] Worker priority from the Desk; the portal's book count kept up with the catalogue
- [x] A quieter search engine: only changed settings, records and page text are sent (0.38.1)

## v0.20 – v0.38: a research library (done)

- [x] Permanent links: ARKs for every book and page (switched on once the NAAN is assigned), tombstones
- [x] Preservation: OCFL copies with SHA-256 fixity checks and PREMIS-style events; a second copy
      (folder or S3-compatible) with automatic repair; books kept on the portal from our copy;
      BagIt exports
- [x] OCR quality scores for every page and book; the search queue under control
- [x] *Page & text*: each page image beside its text, page links, page-level citations; one Cite
      window for the book or the page
- [x] Notes on pages (W3C Web Annotation): private, research groups, public with review; My notes
      with exports
- [x] Proofreading with validation by a second person; re-OCR with Tesseract's Indic models, a
      page part by part or whole books worst first, in several languages at once; a proofreaders'
      work list
- [x] Search in Latin letters for every Indic script (`vachana` finds ವಚನ), phrases, OR and
      words left out
- [x] People & Roles in the Desk, the library at a glance on login, private usage statistics
- [x] Staff see only Research Desk in the Desk; Frappe's own tools stay with Administrator
- [x] Server → Requirements: what the server has and lacks, installing it from the Desk (native)
      or with the upgrade (Docker, OCR languages chosen in `.env`)

- [x] Sharing the loop: corrected pages as open OCR ground truth (once a licence is chosen); notes
      linked to Wikidata people, places and works, with a page for each; the W3C Annotation
      Protocol for other tools; optional DOIs (DataCite) for chosen collections
- [x] A collection on the portal within minutes: catalogue from archive.org's search records in
      bulk, page text in the background; every collection on one page
- [x] Accessibility, first pass (WCAG 2.2 AA, GIGW 3.0): skip link, focus, landmarks, labels,
      Indic text marked with its language for screen readers, read aloud, notes and proofreading
      zones without a mouse, schema.org accessibility metadata, an accessibility statement
- [x] Faster catalogues: books from a metadata file (an `ia` export, CSV or identifier list) or an
      identifier list of any length, the first pass split across every worker; workers and the
      upload size set in the Desk
- [x] **The portal in Kannada and other languages**: a language switch for readers; *Portal
      Translations* in the Desk (every portal phrase with a column per language, missing ones
      shown, edited in place, spreadsheet download and upload), stored as Frappe Translation
      records; the library's name, About page and collections translatable
- [x] Accessibility, second pass: reading settings (size, spacing, colours), the text of every
      book as an accessible EPUB 3 and plain text, axe-core checks of the portal and our Desk
      pages on every change; help pictures of the library itself, retaken from the Desk
- [x] Authority control: authors matched to Wikidata and VIAF, subjects to LCSH, on Desk →
      Authorities; the identifiers in MARC, JSON-LD and DOIs; a page for each person with their
      books (Sears has no open service to match against)
- [x] A cataloguer's review queue (no year or an impossible one, no language or one that doesn't
      match the title's script, authors and titles that look wrong, possible duplicates), with
      quick corrections kept through re-ingest; Settings in tabs by who looks after them, with
      a guide by kind of library
- [x] Giving back to the authorities: people's names in the books' scripts and author links on
      the library's book items, for Wikidata (QuickStatements or sent directly); subjects LCSH
      lacks, listed for SACO proposals

## Next

- [x] **Government and institutional use** ([Governance](governance.md)): the audit log (0.77); levels,
      departments and clearances (0.78); Classified mode (0.79); a read-only public mirror (0.80);
      retention, legal holds and disposal (0.81); directory sign-in with LDAP and single sign-on
      (0.82); a file register (0.83); disclosure requests with redaction (0.86), boxes drawn on the
      page (0.93), photographs and recordings disclosed whole (0.94)
- [x] Old Kannada font text converted to Unicode when a PDF is read (0.84); known classification gaps closed (0.85)
- [x] **A second app for the records office**: the governance code, doctypes, roles and menu are in
      `sok_resdesk_governance`, installed only with `--edition governance`, so a library that does not
      need them has none of it to review (0.87 to 0.91)
- [x] The updater helper looks after its own token, and `./resdesk.sh updater doctor` says why it is not working (0.88)
- [x] A short README, with the long list of what it does in [What Research Desk does](features.md) (0.92)
- [x] An offline install bundle for machines with no internet: `scripts/make-bundle.sh`, then `./install.sh --offline` (0.96)
- [ ] Governance, still open: records intake and signature checks; archival units and deposits cannot be
      classified; the Server page's page total counts classified pages; destroying a record does not
      yet erase its files from storage and backups (see *On hold, and why*)
- [ ] **Accessibility** (details and the full plan: [Accessibility](accessibility.md)): testing with
      blind and low-vision readers using NVDA and TalkBack with Indic voices; later DAISY talking
      books, and sharing with Sugamya Pustakalaya under the Marrakesh Treaty and Copyright Act
      52(1)(zb)
- [ ] Machine drafts for Portal Translations (e.g. IndicTrans2 or a translation service), checked
      by a person before they show
- [x] Books from DSpace, EPrints and any OAI-PMH repository, with their PDFs' text (0.39)
- [x] Loose PDFs in folders, and scans without text read with OCR as they come in (0.40)
- [x] Findable and secure by default: sitemap of every book, descriptions and link previews, security headers, login lock-out, Server → Security (0.41)
- [x] A library system's catalogue (Koha or any MARC) matched to the books here, links sent back (0.42)
- [x] Staff see only Research Desk in the Desk; Frappe's own tools stay with Administrator (0.43)
- [x] Collection pictures from archive.org, shown whole, an admin's own never overwritten (0.44)
- [x] Help pictures that follow upgrades; every OCR language model in the image (0.44)
- [x] Features and institution profiles: what kind of institution this is (profiles that
      combine), nineteen features that can be switched off and are then not collected, and
      suggestions when data arrives that a switched-off feature would handle (0.45)
- [x] The installer asks the kind of institution, the books' languages and about how many
      books (0.46)
- [ ] Help pictures for members-only libraries, taken as a reader account
- [ ] Retake the portal home, search results and book page pictures on a real library (covers loaded, no test records) and put them back in the reader guide and `scripts/screenshots.py`
- [x] IIIF: a manifest for every book, collections, page text as annotations, an image service for books drawn from PDFs (0.47)
- [x] Books from Wikisource, with their proofread page text and images (0.48)
- [x] Each person's own Wikimedia account (OAuth 2.0, encrypted, never shared): gifts to Wikidata under it (0.49)
- [x] Proofread and validated pages sent back to Wikisource after a diff review, with conflict and licence checks (0.50)
- [x] Wikisource, the whole way round: every page's progress kept and shown (0.148); a book started on Wikisource, its scan to Commons and its Index page made (0.149); a whole language taken in with a worklist of books to proofread (0.150); only the books that changed read again, with alerts to proofreaders (0.151); corrections fitted into formatted pages (0.152); authors proposed a Wikidata match (0.153); printed page numbers, subcategories and a link to each page (0.154); a whole book sent in the background (0.156), and empty or missing pages filled from the book's text (0.147)
- [x] Calibre libraries as a source (catalogue and download, read in place) and a small Calibre collection out (0.51, 0.52)
- [x] Repository deposit: people give their own work, a reviewer accepts it, with licences and embargoes (0.53)
- [x] Manuscripts and palm leaves: leaf labels, transcription from blank, folders of leaf images (0.54)
- [x] Folders of photographs as items; IIIF image service level 2 with a deep-zoom viewer (0.55)
- [x] One Desk sidebar with every screen and an Administration section; Frappe's desktop closed (0.56)
- [x] Audio and video with time-aligned transcripts, captions and IIIF manifests (0.57)
- [x] Manuscripts and photographs as features of the libraries and archives that keep them; the *Manuscript library or archive* and *Photograph archive* kinds (0.58)
- [x] Photographs to Wikimedia Commons under the sender's own account, with a review, a licence check and *depicts* (0.59)
- [x] Ground truth released by the people who made it: each contributor's own open licence, a person's review before a set is published (0.60)
- [x] The library in e-reader apps (OPDS), the text of EPUB books, and fewer fields for libraries without manuscripts or photographs (0.61)
- [x] Offline copies of a collection, and ZIM files for Kiwix (0.62)
- [x] Machine drafts of transcripts (speech to text, handwriting recognition) for a person to correct (0.63)
- [x] Archival description: fonds to item (ISAD(G)), a hierarchy on the portal, EAD3 finding aids (0.64)
- [x] A Servants of Knowledge super admin role for the installation's own settings; the footer credit; retries on database snapshot conflicts (0.65.1)
- [x] Page & text, page images and text downloads for logged-in members, to look after bandwidth and make scraping harder (0.65.2)
- [x] Giving a book to the Internet Archive from the portal or the Desk, under the sender's own account, always public (0.66)
- [x] A Connections screen: every outside system by kind, with its status and who may use it (0.66.1)

- [x] Sign-in email that works: Connections → Outgoing email with presets (Resend, Gmail, Microsoft 365 and more), a real test, plain-words errors, and resend or forget failed emails (0.67–0.69)
- [x] **About me**: readers may say who they are, offer to review or proofread, and (privately) what support they need; managers grant roles from the profile (0.68)
- [x] Search queue care: a clear reason when page text waits, repair of a damaged job record, Task history that shows what moves (0.66.4, 0.68.6, 0.69.1)
- [x] Server page: **Log QA** matches errors to the release that fixed them; sections fold away; a version history (0.68.7)
- [x] **Gentle upgrades** (Docker): restart only what a release needs, workers one at a time (0.69)
- [x] Help for readers and administrators on signing in and sign-up email ([Signing in](signing-in.md), [Sign-in email and sign-ups](sign-in-email.md))
- [x] Typing in your own language (jquery.ime) in search and proofreading; proofreading picks languages by code, not a long list (0.71)
- [x] **Self-healing** for the page-text sender and OCR scoring: a watchdog clears the record of a job whose worker stopped and queues it again, and logs each repair (0.72)
- [x] Self-healing for the other Research Desk jobs: a dead job's record is cleared and logged (0.74)
- [x] Re-sending failed emails by itself: the watchdog puts failed emails of the last twelve hours back in the queue; older ones stay failed, because a stale sign-in link is better replaced with **Send a new link** (0.74)
- [x] Messages from visitors: a Contact us page, a Desk inbox and an optional private Telegram alert (0.99); the Telegram alert can be tested and shows on Connections (0.100); a *Message us on Telegram* button (0.101)
- [x] Create an account on one short page, signed in at once, no email to wait for (0.103)
- [x] A public contributors page (/library/contributors) for people who chose to be named in About me (0.74)

## On hold, and why

Things we decided not to do yet, so nobody wonders whether they were forgotten.

| What | Why it waits |
|---|---|
| An OpenSearch adapter (ICU analysers, sharding) | Meilisearch is measured to 50,000 books on one server ([Scaling](scaling.md)); nothing needs more yet, and a second search backend doubles the testing. It starts when a library asks for a size Meilisearch cannot give. |
| OpenScribe, the last digitisation module | It is built at Servants of Knowledge outside this repository; Research Desk takes what it exports as it does Repub's. |
| Machine drafts for Portal Translations | Needs a choice of translation service: IndicTrans2 run here (heavy, GPU) or an outside service (cannot be used in Classified mode, licence and privacy questions). A person would check every draft in any case. |
| Testing with blind and low-vision readers (NVDA, TalkBack, Indic voices); DAISY books; sharing with Sugamya Pustakalaya | Needs readers and a partner agreement under the Marrakesh Treaty, not code. The automated checks (WCAG 2.2 AA) run on every release. |
| Records intake and signature checks | Needs a design with a real records office: what counts as a received record, and which signatures (digital signature certificates, e-sign) must be checked under Indian law. We will not guess the legal rules. |
| Classifying archival units and deposits | They are not items, so the clearance rules do not reach them yet; they need either their own scope rows or a rule that they hang off an item. A design choice before any code. |
| Erasing a destroyed record's files from storage and backups; protecting the end of the audit log | Backups are the library's own and hold older copies by design; the end of the log is protected only if its last line is written down somewhere else. Both need a policy from the institution, then a small feature. |
| Single sign-on leavers, two-factor login | Cannot be tested without a real provider; Keycloak ([Keycloak](keycloak.md)) is the planned reference. |
| Archival authority records and accessions | Wait for a partner archive that needs them; ISAD(G) and EAD3 cover description today. |
| A machine-draft engine bundled in the image | Whisper and Kraken models are large; a bundled engine would double the image for libraries that never transcribe. Today it is chosen in Settings. |
| EDI, ILL protocols (ISO ILL, NCIP), payment providers other than Razorpay | Budgets, invoices, serials, interlibrary loan and online payment of fines are built ([Members, lending and acquisitions](lending.md)); these need a library that wants them and, for each provider, a real account to test against. |
| Moving patrons, items, loans and fines from Koha into Research Desk | Today only Koha's catalogue records come across ([Koha](koha.md)). An importer needs a real Koha export to map from, and a library that wants to move; it would be one-way, run as a dry run first, and safe to run twice. |
| DOIs and permanent links for everyone | ARKs need the library's NAAN and DOIs need a DataCite membership: both are the library's to obtain; the software is ready. |
| Help pictures for members-only libraries; retaken portal pictures with real covers | Need a library with real books; `./resdesk.sh screenshots` takes them. |
| A browser test against a live Desk (the governance menu, the dialogs with real data) | The cover-parts dialog is tested in a browser against a stand-in for the Desk (0.98); a test against a live Desk needs a seeded Docker site in CI. |
| Verifying the legal facts of the government guide for India and Karnataka, and an audit by a CERT-In empanelled auditor | Needs the institution's legal and security officers; the software cannot do it. |

## v1.0: library-grade

- [ ] A pluggable search backend: Meilisearch stays the default; an OpenSearch adapter (ICU analysers for Indic scripts, sharding) for very large page indexes, chosen in Settings, behind the same `search.py` interface
- [x] Holdings, patrons and circulation stay with Koha when the library runs it: Research Desk works alongside it ([Koha](koha.md#what-stays-in-the-library-system)) (0.65)
- [x] Members with ID cards, lending, holds, fines and acquisitions for libraries without a library system: off by default ([Members, lending and acquisitions](lending.md)) (0.105)
- [x] Claims to vendors (a letter and a note that it was sent), several titles in one subscription, and a self-service kiosk with card and PIN (0.108)
- [x] Invoice lines with GST (CGST/SGST or IGST from the GSTINs), checked line by line against the order (0.107)
- [x] Budgets and invoices with a three-way check, periodicals (serials), interlibrary loan in both directions, and online payment of fines through Razorpay ([Members, lending and acquisitions](lending.md)) (0.106)
- [x] SRU 1.2 target for older library systems; Z39.50-only clients through a gateway ([SRU](sru.md)) (0.65)
- [x] Usage statistics in COUNTER form: the Title Master Report with investigations; requests are not recorded ([Usage reports](usage-reports.md)) (0.65)
- [ ] OpenScribe, the last module of the digitisation workflow (in progress at Servants of Knowledge; TTScribe scanning and Repub processing are built)

Ideas and priorities welcome: open an issue.
