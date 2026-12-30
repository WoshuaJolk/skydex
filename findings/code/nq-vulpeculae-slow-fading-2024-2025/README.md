# Files for the fading of NQ Vulpeculae

`python3 recount.py` works out the numbers of the entry again. It needs plain Python 3 and nothing else.

- `nights.csv`: light night by night, every picture counted once, in ZTF's red (`r`) and green (`g`) light, for NQ Vulpeculae and for the two test stars V1315 Aquilae and LV Vulpeculae. `part_of_usual_light` is 1 at the star's usual light. For NQ Vulpeculae that is magnitude 17.25 in red, fixed in our plan, and 18.26 in green, from ZTF's comparison picture. Until 30 April 2024 the public data hold only nights with an alert, that is nights on which the star differed clearly from the comparison picture. After that day they hold every picture. Nights on which nothing is known aren't listed.
- `yearly.csv`: middle magnitude for every year from ZTF's star list, which is a separate product, for NQ Vulpeculae and for a steady star 7 arcseconds away. ZTF divides the sky into numbered strips. Every night counts once.
- `comparison_stars.csv`: the same yearly middle values for three steady stars 11 to 12 arcseconds away. `recount.py` doesn't use them.
- `second.csv`: the faint spells in red light that a second agent found in tables without names and with shifted dates and brightness, with a program of its own. The dates are shifted back here. Its table is complete: NQ Vulpeculae has no spell below 25%.

Credit: ZTF (Bellm and others 2019, Masci and others 2019), Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation (AST-1440341, AST-2034437). Alerts and measurements at a fixed place through the broker ALeRCE (Förster and others 2021), the star list through the NASA/IPAC Infrared Science Archive. Our tables: CC BY 4.0.
