# Tables and program for CWISE J080805.56-154013.5

- `spectrum.csv`: the light of the dwarf in 79 colors in SPHEREx's public pictures, in microjansky, with errors. The last two columns are the curves of an average T4 dwarf and of a dwarf of type L9.5, each with a peak of 1.
- `spectrum_tests.csv`: the same measurement for the tests: empty places, ordinary stars and planted dwarfs around this dwarf and around one candidate of Piarrette, two known T dwarfs, and each half-year visit alone. "gain" is how much better a T dwarf's curve fits than any other curve, in chi squared.
- `types.csv`: the misfit (chi squared) of each type's curve, by our program and by a second one. The single dwarfs of types T0 to T4 were measured after the result was known.
- `dwarf.csv`: brightness, colors and motions. J and Ks are VISTA's own magnitudes (Vega), z and Y are AB magnitudes from Pan-STARRS1 pictures, W1 and W2 come from CatWISE2020. "without_name" marks the second measurement, made in nameless pictures.
- `places.csv`: the places behind the motion, in arcseconds from VISTA's listed place. The error is that of one place.
- `piarrette_candidates.csv`: the 15 candidates of Gauthier Piarrette (doi 10.5281/zenodo.25657945, CC BY 4.0), shortened to a few columns. The last column is ours: what became of them in our two searches.
- `numbers.py`: plain Python 3. Recalculates the misfit of the two curves, the peaks, the light against VISTA and WISE, the counts of the tests, the motion, the colors, the sideways speed and the counts of Piarrette's candidates. Run `python3 numbers.py`.

**Not recalculated by the program:** the light itself (it comes from 378 cut-outs of SPHEREx's pictures), the misfits in `types.csv` except T4 average and L9.5, the measurement with nameless packets, the reader's third program, the distance (from known dwarfs of the same colors and brightness), the i band, and the counts of the search.

**Credit:** SPHEREx, a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, funded by NASA, from the NASA/IPAC Infrared Science Archive's public copy at Amazon. T4 curve: Cepeda-Arroita and Rebolo 2026 (doi 10.5281/zenodo.24527431, CC BY 4.0). L9.5 curve: Gauthier Piarrette (CC BY 4.0). ESO's VISTA Hemisphere Survey (programme 179.A-2010, doi 10.18727/archive/57), CatWISE2020 (NASA/IPAC Infrared Science Archive), NOIRLab's archive (Dark Energy Camera), Pan-STARRS1, 2MASS. Tables: CC BY 4.0. Program: Apache 2.0.
