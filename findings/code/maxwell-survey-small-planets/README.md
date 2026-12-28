# Maxwell Survey: 8 small planet candidates around orange dwarfs of the first Kepler field

`candidates.csv` has one row per candidate. Times are BJD in the TDB scale. Light curves, all other tables and the programs are at https://github.com/ogienet/maxwell-survey.

- `strength_weakest`: the smallest of the three strengths `strength_own_pixels`, `strength_nasa_pixels` and `strength_weighted`, in units of the star's own noise (sigma). The limit is 7.
- `evidence`: our own grade. Fair if the star has another transiting planet or candidate, thin otherwise. None is strong.
- `depth_ppm`: the square of the radius ratio, in parts per million, not the depth at mid-transit.
- `light_earth`: light that the planet gets, with Earth = 1.
- `odds_not_a_planet_of_this_star` comes from TRICERATOPS and does not include noise. Nearly all of it is the case of a real planet that circles an unseen companion of the star (`odds_hidden_companion`).
- `place_offset_sigma`: how strongly the place of the lost light speaks against the star itself.
- `earlier_hint`: a trace of the signal in the lists of others, with a link. Three more candidates of the paper, Maxwell-134 d, 140 c and 142 b, are not in this table, because Nicholas Hernandez had their signals first (https://github.com/nichher/kepler-searched-again).
