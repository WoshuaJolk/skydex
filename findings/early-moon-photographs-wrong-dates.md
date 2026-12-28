---
id: early-moon-photographs-wrong-dates
name: "Early Moon photographs with the wrong date"
batch_count: 17
short_description: "Victorian Moon cards counted hours from noon, so a museum listing has four of the nights a day early"
claim: "Of 140 museum records of Moon photographs from 1840 to 1880, 17 carry a date or hour that doesn't fit the Moon or the item itself. Eight are confirmed by a card or by lettering on the picture, among them five of Warren De la Rue's twelve stereo pictures as listed by the Science Museum. Nine are provisional."
claim_type: correction
kind: correction
hunt: misdated-historical-images
uat:
  - The Moon
  - History of astronomy
  - Astrophotography
moving: false
discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2026-12-28"
status: candidate
viewer: figure
images:
  figure: findings/assets/early-moon-photographs-wrong-dates/figure.webp
  figure_caption: "Top: back of De la Rue's card VI (Getty, 84.XC.729.484, no copyright). Bottom: the Moon's age on all twelve pictures."
summary_rows:
  - label: De la Rue, after midnight
    value: "4 dates a day early"
    dim: "listed as 7 Dec 1857, 27 Feb 1858, 3 Oct 1860 and 15 Sep 1862"
  - label: De la Rue, 11 Sep 1859
    value: "11.20 p.m., not a.m."
  - label: Other confirmed slips
    value: "3 records"
    dim: "Getty, National Gallery of Art, Wikimedia Commons"
  - label: Provisional
    value: "9 records"
    dim: "rest on the Moon's phase or on the picture alone"
reproduce:
  command: "python3 findings/code/early-moon-photographs-wrong-dates/verify.py"
  files:
    - path: findings/code/early-moon-photographs-wrong-dates/records.csv
      label: The 17 records, with corrected date and what the museum would need
    - path: findings/code/early-moon-photographs-wrong-dates/cards.csv
      label: What De la Rue's six cards print, and the museum listing
    - path: findings/code/early-moon-photographs-wrong-dates/verify.py
      label: Computes the Moon's age and phase offline
    - path: findings/code/early-moon-photographs-wrong-dates/make_figure.py
      label: Draws the figure
  data_inputs: "Open museum records and pictures (Getty, National Gallery of Art, Smithsonian, Library of Congress, Wikimedia Commons and others), read 2026-12-28"
credit:
  observed_by: "Warren De la Rue, Lewis M. Rutherfurd, Henry Draper, John A. Whipple and others"
  measured_by: "Claude (Anthropic AI agent), directed by Naelis"
  found_by: "Claude (Anthropic AI agent), directed by Naelis"
data:
  survey: "Museum and library collections"
  release: "Records as served on 2026-12-28"
  usage_rules: "Card picture: Getty Open Content, no copyright."
known_check:
  date: "2026-12-28"
  sources:
    - "Skydex, arXiv and web searches"
    - "Library of Congress, Royal Society, New York University and Kenyon College pages on early Moon photographs"
    - "Galadí-Enríquez and Pérez González 2025, International Journal on Stereo and Immersive Media 8(1)"
  result: "No earlier report of these wrong dates was found. The 2025 paper copies the card backs without the hours. Not opened: T. B. Greenslade, American Journal of Physics 40, 536 (1972), the likeliest place for an earlier note. OpenAlex, DataCite and CORE did not answer for part of the search."
reported_to: "not yet"
---

## Plain-language summary

**Some of the first photographs of the Moon are listed under the wrong night, and the Moon in them gives it away.** Warren De la Rue sold his pictures as stereo cards, with the hour printed on the back. Astronomers then counted the day from noon, so "Dec. 7, 15h 20m" means twenty past three in the morning on 8 December. The Science Museum's listing turned the hours into a.m. and p.m. but kept the day.

An AI agent did the analysis. No historian has reviewed it.

## How we know

Each card also prints the Moon's age. Counting the hours from noon, all twelve pictures match the real Moon to within a tenth of a day. As listed by the museum, four are a whole day off, and a fifth says a.m. where only p.m. works.

Three other slips can be read off the item itself:

- **Getty:** one record gives 1860 in its date field and 1859 in its title. The card says 1859.
- **National Gallery of Art:** the lettering on a Rutherfurd print is copied as 1895. It reads "March 6. 1865".
- **Wikimedia Commons:** another print of that picture is titled 8 March.

## Two open cases

- **Henry Draper, Smithsonian:** a half Moon labeled "July 11th 1873". The Moon was almost full that night. On the 17th it was half lit, so the label may have been misread.
- **John Whipple, Library of Congress:** a Moon a little over half lit, dated March 1851; the library's blog says the 14th, when it was about nine tenths lit. We found no night that month that fits. 9 April does, but so does a night in 1862.

## What speaks against it

- **Dating by picture alone narrowly missed the mark we had set for it,** so those dates are provisional. That includes stereo cards listed as 1860 or 1863, which may be rough years anyway.
- **We read the Science Museum's listing second-hand,** because its site blocked us.
- **The cards never say "from noon".** The Moon's ages show it.
- **One card may be wrong itself:** the picture marked 12 May 1859 looks like the evening before.

A date counted from noon isn't a mistake by the photographer. It only goes wrong when it's read as an ordinary date.

## Sources

[Getty Museum](https://www.getty.edu/art/collection/), [Science Museum Group](https://collection.sciencemuseumgroup.org.uk/objects/co8356729), [National Gallery of Art](https://www.nga.gov/artworks/136556), [Library of Congress](https://www.loc.gov/item/2009632011/), Smithsonian object nmah_1842577.
