from design import *
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, gaussian_filter

p = pd.read_csv("plates.csv").set_index("plate")
frames = []
for k in ["mf07379", "mf07380"]:
    a, h = fits.getdata(k + ".fits", 1, header=True)
    # A common tangent-plane cutout, excluding the edge of the plate.
    ref = WCS(naxis=2)
    ref.wcs.ctype = ["RA---TAN", "DEC--TAN"]
    ref.wcs.crval = [76.4, 15]
    ref.wcs.cdelt = [-0.0082, -0.0082]
    ref.wcs.crpix = [460, 360]
    y, x = np.indices((720, 920))
    xx, yy = WCS(h).all_world2pix(*ref.all_pix2world(x, y, 0), 0)
    im = map_coordinates(a.astype(float), [yy, xx], order=1)
    im = im - gaussian_filter(im, 9)
    lo, hi = np.percentile(im, [37, 99.97])
    s = np.arcsinh(8 * np.clip((im - lo) / (hi - lo), 0, 1)) / np.arcsinh(8)
    f = Image.fromarray(np.uint8(s[:, :, None] * [235, 239, 238] + [6, 13, 17]))
    t = ImageDraw.Draw(f)
    t.rounded_rectangle((18, 18, 437, 78), radius=8, fill=bg)
    t.text(
        (35, 31),
        k.upper() + "   •   FITS " + h["DATE-OBS"][:4],
        font=font(31, True),
        fill=fg,
    )
    frames.append(f)
save(frames, delay=1750)
f = Image.new("RGB", (1100, 770), bg)
d = ImageDraw.Draw(f)
d.text(
    (42, 30), "The dates on the original plate jackets", font=font(42, True), fill=fg
)
for x, k in zip([42, 573], ["mc27709", "mf07380"]):
    im = Image.open(k + ".jpg")
    w, h = im.size
    v = im.crop((int(0.65 * w), int(0.038 * h), int(0.933 * w), int(0.47 * h))).resize(
        (485, 485), Image.Resampling.LANCZOS
    )
    f.paste(v, (x, 116))
    r = p.loc[k]
    d.text(
        (x, 629),
        "Jacket    " + ("6–7 Apr 1935" if k[0:2] == "mc" else "11 Dec 1920"),
        font=font(31, True),
        fill=mint,
    )
    d.text(
        (x, 685),
        "FITS        " + pd.Timestamp(r.scan_time).strftime("%d %b %Y"),
        font=font(31, True),
        fill=amber,
    )
save([f], "detail")
