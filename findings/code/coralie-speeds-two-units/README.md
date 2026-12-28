# Two units in the list of star motions: files

`python3 check_numbers.py` counts the numbers of the entry again. It needs Python 3, nothing else, and takes less than a second.

**stars.csv**, all 401 stars with a listed motion. `listed_motion_east`, `listed_motion_north`: as in the archive's list. `unit_of_the_list`: thousandths (touched), arcseconds (fine) or unknown (no motion in Gaia's list). `real_motion_...`: from Gaia, in thousandths of an arcsecond a year. `largest_false_speed_m_s`: the largest error among the star's public CORALIE speeds of version 3.3.12.

**false-speeds.csv**, the false part of each of the 6,430 speeds, in meters a second, as it is and after taking off the middle value of each camera. It is rounded to 0.1 m/s. Whoever counts there gets 4,550, 1,319 and 522 instead of 4,556, 1,322 and 523, and 3,061 instead of 3,071. Above 50 m/s they also get 64 stars instead of 65, because WASP-144 lies at 50.0.

**series.csv**, one line for each star with one camera. `predicted`: spread of the false part if the motion is taken 1,000 times too large. `new_off`, `old_off`: spread of the archive's correction against our own, newest and older version. `F_new`, `F_old`: how many times the real motion was used, with error and rest. `slope`: do the speeds follow the corrections? `dv`, `dv_after`: difference between the versions before and after taking the error out. Speeds in m/s. The older camera CORALIE98 stands here, too, but isn't counted: 69 series, all listed in arcseconds and all right. By the list we had expected 111 series in thousandths with 10 m/s or more. Three had too few exposures in both versions, so 108 are counted.

**numbered.csv**, the second measurement beside the key. **numbered-places.csv** and **numbered-corrections.csv** are what the second agent got: places and two columns of corrections (km/s) for 18 series, four of them with an error that we planted. Apart from these four planted errors, both columns are the archive's own.

**other-cameras.csv**, the same check for HARPS and ESPRESSO.

**A check from scratch.** The last part of `check_numbers.py` takes the eight numbered series in thousandths and a simple orbit for the Earth, good to about 1 in 1,000. It finds the motion taken 999 to 1,014 times too large.

**repair/**, for people who use the speeds. These programs need numpy, scipy and astropy.
- `python repair/repair.py TABLE.json OUT.csv MOTION_EAST MOTION_NORTH` writes date, camera, the archive's speed, the false part and the repaired speed. The motion is the star's real one in thousandths of an arcsecond a year (Gaia's `pmra` and `pmdec`).
- `TABLE.json` is the archive's answer for one star. `repair/load.py` shows the request. It asks for one star at a time, six seconds apart, and stops at the first refusal. Please keep it that way.
- `repair/sky.py` works out the Earth's motion, `repair/measure.py` fits how many times too large the motion was.
- Test it first on a star listed in arcseconds: the false part has to be zero.

**Not recounted here:** the counts from the unrounded values, the zero points of the two versions, the trap with the dates, the noise behind the missed mark, the two published planets, and the largest false part of the stars without a motion in Gaia.

**Credits.** Speeds and list: CORALIE spectrograph on the Euler telescope, Geneva Observatory, through its archive DACE. Motions: ESA's Gaia mission (DR3), through VizieR. Earth's motion: astropy. Our text and tables CC BY 4.0, programs Apache 2.0.
