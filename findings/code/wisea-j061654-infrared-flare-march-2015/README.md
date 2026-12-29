# Files for the infrared source in Orion

`python3 recount.py` works out the numbers of the entry again from the tables here. It needs plain Python 3 and nothing else.

- `light-curve.csv`: both measurements on the 21 visits of the satellite WISE, March 2014 to March 2024. w1 is light of 3.4 microns, w2 of 4.6.
  - **First measurement:** a flux of 1 has magnitude 22.5. `scatter` is the scatter of a single exposure. The error of a visit is about 1.25 times that, divided by the root of the number of exposures.
  - **Second measurement:** the helper's own counts with the error of a visit. 1 count has magnitude 20.5.
- `test-points.csv`: the ten points of the second measurement, what each one was and what the helper answered. The helper got them without names, with the 21 visits in an order drawn by lot. `flare_in_visit` and `answer_visit` are the numbers of the visits in `light-curve.csv`. For flares the magnitude is that of the flare. For the source, "true" is our first measurement.
- `lists.csv`: the 250 star lists and catalogs in the library VizieR that we asked, the copy and the day, whether the source is in them, and the distance of the nearest entry where it is known.

## Marks fixed before the second measurement

- All three planted flares have to be called a flare, in the right visit, each within 0.25 magnitudes at 3.4 microns and 0.35 at 4.6. No empty place, steady star or planted steady light may be called a flare. **Kept.**
- The source has to be called a flare in the visit of March 2015, within 0.25 magnitudes of 13.24 and 0.35 of 12.44, and 7 to 16 times as bright as the middle of its other visits at 3.4 microns. **Kept.**

It took three helpers. The first couldn't save its files, the second ran out of time, and neither gave a value. The third used the second one's programs after checking them, and wrote down its rules before it looked at the ten points.

## The main test, which ended at the count

We wanted to take flares like this one from the public catalog VarWISE (Paz and others 2026) and see what kind of things they are. We took its sources of the types "cv" and "sn" within 10 degrees of the Milky Way's plane that are fainter than magnitude 14.5 at 3.4 microns: 2,701.

- Only 197 of them change by 1 magnitude or more, and only 9 of these are of a known kind. We had asked for 15.
- Our source isn't among the 2,701.
- For 148 of the 197 the catalog itself gives a chance above one half that the leftover image of another star made the change.

So no light curve was compared.

Data: WISE, NEOWISE, AllWISE and VarWISE (NASA/IPAC Infrared Science Archive and its public copy at Amazon); lists through VizieR. Our tables: CC BY 4.0.
