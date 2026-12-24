# QA Checklist — v1.1 Production Hardening

## A. Source lock
- [ ] every source asset has a stable `asset_id`
- [ ] checksum recorded when available
- [ ] authority rank documented for conflicting assets
- [ ] all expected logical pages have a `source_page_id`
- [ ] Roman numerals / covers / inserts use `printed_page_label`, not forced integers

## B. Normalization
- [ ] orientation correct
- [ ] crop/perspective/dewarp checked when needed
- [ ] normalization does not remove source evidence
- [ ] normalized derivative traceable to original asset

## C. Semantic page model
- [ ] reading order represented
- [ ] headings/paragraphs/quotes/lists separated correctly
- [ ] footnotes remain footnotes
- [ ] uncertainty is explicit, never silently repaired
- [ ] bounding boxes recorded where interaction/search-overlay needs them

## D. Page fidelity
- [ ] correct source page
- [ ] correct printed page label
- [ ] correct first words
- [ ] correct last words
- [ ] no spillover from adjacent page
- [ ] headings match source
- [ ] quotations match source
- [ ] italics/emphasis represented
- [ ] superscript markers correct
- [ ] footnotes remain on correct page

## E. PDF quality
- [ ] intended pages are selectable/searchable for reconstructed master
- [ ] facsimile master preserves source visual content
- [ ] no clipping
- [ ] no overlap
- [ ] no missing glyphs
- [ ] no unintended blank pages
- [ ] page geometry/rotation expected

## F. Master integrity
- [ ] sequence indexes continuous
- [ ] no duplicate page signatures
- [ ] no missing logical pages
- [ ] source → output page mapping documented
- [ ] bookmarks/outlines preserved or deliberately rebuilt
- [ ] metadata present and versioned
- [ ] merge was transactional
- [ ] master version incremented

## G. Ebook / Heyzine
- [ ] bookmarks
- [ ] TOC links
- [ ] chapter links
- [ ] P0 fallback links
- [ ] interaction map validates against schema
- [ ] page role and priority are separate
- [ ] live tap audit
- [ ] mobile QA

## H. Release
- [ ] source manifest validates
- [ ] semantic models validate
- [ ] QA report generated
- [ ] release manifest includes output SHA-256 values
- [ ] required gates PASS
