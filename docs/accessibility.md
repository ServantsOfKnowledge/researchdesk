# Accessibility

Research Desk is for everyone who reads, including people who are blind or have low vision, people
who read with a screen reader, a magnifier or their voice, people who cannot use a mouse, and
people with dyslexia or cognitive disabilities. In India that is a legal duty as well as the
library's purpose: the Rights of Persons with Disabilities Act 2016 (sections 40–46), the
Guidelines for Indian Government Websites (GIGW 3.0) and the Indian standard IS 17802 all expect
public digital services to be accessible, and section 52(1)(zb) of the Copyright Act lets
libraries make accessible copies for people with print disabilities.

This page says what works today, what does not yet, the standards Research Desk follows, and the
plan. It doubles as the library's **accessibility statement**: tell the library about anything
that gets in your way (see *Reporting a problem*).

## What works today

**Moving around**

- **Skip to content**: the first Tab on every portal page jumps past the menu to the page itself.
- **Keyboard**: everything on the portal works with the keyboard: search, filters, the reader
  (← → turn pages), citations, My list and notes. The focus ring is drawn clearly in every theme.
- **Landmarks and headings**: one main area per page, labelled filters and results, headings in
  order, so screen-reader users move by region and heading.
- **Labels**: every field, menu and button has a name a screen reader reads out.
- **Status messages** (result counts, saving, OCR progress, reading aloud) are announced without
  moving focus.
- **Less motion** for readers who ask their system for it; colours follow Windows' high-contrast
  mode.
- Works at 200% zoom and on a phone held upright (no sideways scrolling).
- **Reading settings** (**Aa** at the top of every page): text size, line spacing, letter and
  word spacing (the WCAG 1.4.12 values), and colours (high contrast, light on dark, sepia), kept
  by the reader's browser and applied before the page is drawn.

**Indian languages**

- Titles, page text, quotes and search results carry their **language** (Kannada `kn`, Hindi
  `hi`, Tamil `ta`…), worked out from the script they are written in, so screen readers (NVDA,
  JAWS, TalkBack, VoiceOver) switch to the right voice instead of reading Kannada with an English
  one.
- Search in Latin letters for any Indic script (`kanakadasa` finds ಕನಕದಾಸ) helps readers who
  cannot type in the script.

**Reading**

- **Easy reading** is a third way to read: one page of the book's text at a time, big and calm,
  with a text size, serif or sans letters, Light, Sepia or Dark colours, line spacing and column
  width that you choose and the browser keeps. Previous and Next, the arrow keys, a swipe or a
  slider turn pages; the book's Contents lets you jump; *Continue reading* returns to where you
  stopped. Books set to *Read only* or *Research only* keep Page & text as their only reader.
- **Page & text** shows each page's OCR text beside its image: text a screen reader reads, a
  magnifier enlarges and a braille display shows. Proofread pages are the most reliable.
- **Read aloud** (Page & text) speaks the page with the device's own voice for the book's
  language, where it has one: Android and Chrome have Kannada, Hindi, Tamil, Telugu, Malayalam,
  Bengali, Gujarati and Marathi voices; Windows and macOS have voices to add.
- archive.org's own reader, also on every book page, has its own **Read aloud** and keyboard
  controls.
- **The text to download**: every book with text has an **EPUB 3** (the language of the text,
  the printed page numbers as a page list, a table of contents, and EPUB Accessibility 1.1
  metadata saying how much of the text people checked) and **plain text**, for reading apps,
  screen readers, braille displays and large print. Checked with W3C EPUBCheck.
- Every page image has a text name (*Page image 12*). The book's page says whether text is
  available (schema.org accessibility metadata, read by search engines and accessibility tools).

**Notes and proofreading without a mouse**

- **Add a note** (Page & text) writes a note on the whole page, or on words you type or paste;
  words selected with Shift and the arrow keys (caret browsing, F7) also offer the note bar.
- Proofreading zones: **Add a zone**, then on the zone in the list the arrow keys move it and
  Shift with the arrow keys resizes it; each zone says where it is.

**Typing and choosing languages**

- **Type in your own language** (**Type in…** beside search boxes and the proofreading text, or
  Ctrl+M): Kannada, Hindi, Tamil and 20 more languages on any keyboard, with several ways of
  typing where a language has them. It follows the portal's language and is kept in the browser.
  Helpful to readers without an Indic keyboard or with a motor difficulty (transliteration needs
  fewer keys than hunting for letters). On a phone the helper is hidden, to leave the search box
  its room; the phone's own keyboard for the language does the same job.
- **No long lists of languages**: proofreading shows the book's languages as buttons and takes a
  language by its code (`kan`) or a bit of its name, with suggestions as you type, so the editor
  stays next to the page image and the page is short to move through with a screen reader or a
  magnifier.

**Signing in and telling the library what you need**

- **About me** (`/library/profile`) is optional and short. Every box has a visible label, related
  boxes are grouped with a heading, limits ("up to 600 characters") are said beside the box, and
  the choices have large targets. Browsers can fill in the organisation, role, country and website
  (the fields say what they are for), and the support boxes never are.
- A problem when saving is read out at once and takes the focus; a success is announced politely.
  Nothing can be typed while the saved answers are still arriving, so nothing is overwritten.
- Readers can say, privately, that they are blind, have low vision, are deaf or hard of hearing,
  have a motor difficulty or dyslexia, and what would help. Only the person and the library's
  managers see it ([Signing in](signing-in.md)).

**Out of the box from Frappe**: the page's language and direction (`<html lang>`, right-to-left
for Urdu), a main landmark, an accessible menu button on phones, and the portal in other
languages (Frappe translations: a language switch at the top of the portal, inside the menu on a phone, when the library
offers Kannada or another language).

## Not yet

- **Marking a region of a page image** and **drawing a zone** on the image itself still need a
  mouse or a finger; keyboard users use *Add a note* and *Add a zone* instead (a zone, once
  added, is moved and resized with the arrow keys).
- **Pages OCR reads badly** (faint print, old type, a script or language the OCR model is weak in)
  give a screen reader poor text. A scan with no text layer at all is read with OCR as it comes
  in, so most books have text; proofreading, and re-OCR of the worst books, fix the rest page by
  page. A page image on its own has only its text name (*Page image 12*).
- **The Desk** (the staff side) is Frappe's own interface: it works with the keyboard and has
  shortcuts, but it has not been tested with screen readers by us. Our own Desk pages (Server,
  People & Roles, Background Jobs, Portal Translations, Help) are checked with axe-core like the
  portal; Frappe's menus, lists and forms around them are not ours to fix here.
- **DAISY** talking books are not offered (EPUB 3 and plain text are); the PDF is archive.org's
  image PDF.
- No testing yet **with disabled readers** themselves; automated checks find only part of the
  problems.

## What we have done, release by release

| Release | What changed for accessibility |
|---|---|
| 0.31 | the first audit: skip link, focus ring, labels, landmarks, the language of Indic text, notes and zones by keyboard |
| 0.35 | reading settings (text size, spacing, colours), accessible EPUB 3 and plain text, axe-core in CI on every change, our Desk pages checked |
| 0.57 | recordings: a transcript beside the player, timed to the audio, and captions |
| 0.61 | the text of EPUB books, so they can be read, searched and downloaded as text |
| 0.68 | **About me**: readers can say they are blind, low-vision, deaf or hard of hearing, or have a motor difficulty or dyslexia, and what would help; managers can offer support |
| 0.70.1 | the review below: About me fixes, and the page joins the CI accessibility check |
| 0.71 | typing in your own language (jquery.ime) in search boxes and proofreading; proofreading languages by code instead of a long list |
| 0.137 | **Easy reading**: one page of text at a time, with size, typeface, colours and spacing the reader chooses |
| 0.140–0.143 | a lighter home page: the links in a **Browse** menu, search options on one line, and on a phone the search box with its **Search** button as an icon |

## Review of the About me page (October 2026, v0.70)

A code-level review against WCAG 2.2 AA (no screen reader or browser run: that is still to do).
Found and fixed in 0.70.1:

| # | Finding | Criterion | Fix |
|---|---|---|---|
| 1 | The form carried `autocomplete="off"`, so browsers could not fill the organisation, role, country and website | 1.3.5 | each field says what it is for; the support boxes stay unfilled |
| 2 | A failed save always said "Could not save" and the reason was dropped | 3.3.1 | the reason is shown, announced as an alert and takes the focus |
| 3 | The boxes could be typed in before the saved answers arrived, then overwritten | 3.2.2 / 4.1.3 | the form is locked (and marked busy) until they arrive |
| 4 | Character limits were not said | 3.3.2 | each limit is written beside its box and tied to it |
| 5 | Radios and ticks had the browser's small size | 2.5.8 | 44 px rows with larger controls |
| 6 | The examples in a box's grey hint vanish as you type | 3.3.2 | kept: the label carries the meaning, the hint is only an example |

Not found: unlabelled controls, missing groups, colour contrast below 4.5:1, or keyboard traps.
The page is now in `scripts/a11y_check.py`, so axe-core checks it on every change.

## Reporting a problem

Write to the library (the contact on the About page) with the page's address and what got in the
way. Staff: problems with the software itself go to
<https://github.com/ServantsOfKnowledge/researchdesk/issues> with the label *accessibility*.

## Standards

| Standard | What it covers | Research Desk |
|---|---|---|
| **WCAG 2.2, level AA** (W3C) | the web content rules everyone uses | the target for the portal and our own Desk pages |
| **GIGW 3.0** (Government of India, 2023) | government and publicly funded websites; WCAG 2.1 AA plus an accessibility statement, multilingual content, and feedback | followed; this page is the statement |
| **IS 17802** (BIS, 2021) | the Indian standard for accessible ICT, in line with Europe's EN 301 549 | followed through WCAG 2.2 AA |
| **ATAG 2.0** (W3C) | tools people use to write content: here, notes and proofreading | the keyboard paths above; the rest on the roadmap |
| **WAI-ARIA 1.2 and the APG patterns** | how custom controls tell screen readers what they are | used for the note bar, zones, reader and dialogs |
| **schema.org accessibility metadata**, **EPUB Accessibility 1.1** | describing how accessible a book is | on every book page; for EPUB exports when they come |
| **Marrakesh Treaty**, Copyright Act **52(1)(zb)** | accessible copies for people with print disabilities | the basis for sharing with Sugamya Pustakalaya (roadmap) |

## How it was checked (October 2026, v0.31)

1. **Automated**: axe-core 4.13 (WCAG 2.0–2.2 A and AA, plus best practice) on every portal page
   and on the reader, notes and proofreading in use. Before: two main landmarks on the search
   pages, unlabelled menus and text areas (notes, proofreading), thumbnail links with no name,
   headings out of order and a badge below 4.5:1 contrast. After: none on the pages checked.
2. **By reading the code**: keyboard paths, focus, language of text, live messages, motion.
   This found what axe cannot: Indic text announced in the wrong voice, notes and zones only by
   mouse, no skip link, no visible focus ring.
3. **Keyboard-only run** in a browser (CI-style test): skip link, adding a note by typing its
   words, adding and moving a zone with the arrow keys.

4. **In CI, on every change** (since v0.35): `scripts/a11y_check.py` runs axe-core on the
   running portal (home, search, inside the text, collections, About, help, a book page and Page
   & text, at desktop and phone width) and on our Desk pages; a serious or critical problem
   stops the release. The findings are kept with each CI run (*a11y-report*). Run it on your own
   install the same way (see the script's first lines).

5. **About me** reviewed in October 2026 (above), and checked in CI from 0.70.1.

Not done yet: testing with NVDA and Kannada/Hindi voices, TalkBack on Android, and readers who use
them every day.

## Roadmap

**Next**

- [ ] Test with blind and low-vision readers through a partner (e.g. Mitra Jyothi, Bengaluru; the
      National Association for the Blind), using NVDA and TalkBack with Indic voices; fix what
      they find
- [x] The accessibility checks above in CI (axe-core on the rendered portal pages), so nothing
      slips back (v0.35)
- [x] Reader settings: text size, line spacing, letter and word spacing, and high-contrast,
      dark and sepia colours, kept per reader (v0.35)
- [x] Our own Desk pages checked against WCAG 2.2 AA with axe-core, in CI (v0.35)

**Later**

- [x] **Accessible downloads**: EPUB 3 with page numbers and accessibility metadata, and plain
      text, for every book with text (v0.35)
- [ ] DAISY talking books via the DAISY Consortium's tools; Ace by DAISY checks of the EPUBs
- [ ] **Sugamya Pustakalaya** (India's online library for people with print disabilities, run by
      the DAISY Forum of India): share proofread books under section 52(1)(zb) and the
      Marrakesh Treaty, including books for members only
- [ ] Test typing in your own language (jquery.ime) and the language box with NVDA, JAWS and TalkBack
- [ ] Marking regions and drawing zones by keyboard on the image itself
- [x] Scans without text are read with OCR as they come in, and the worst books can be re-OCR'd (v0.40)
- [ ] Better text for the pages OCR still reads badly: proofreading drives
- [ ] Plain-language help, and the help pages themselves in Kannada and other languages
- [ ] Contribute fixes for Frappe's Desk upstream where staff using screen readers need them
