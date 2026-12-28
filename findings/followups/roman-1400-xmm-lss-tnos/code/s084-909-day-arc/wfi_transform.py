"""Support for the delivered Roman WFI GWCS transforms without loading any image buffers."""

from pathlib import Path
import yaml, re, numpy as np


class Loader(yaml.SafeLoader):
    pass


def tag(loader, name, node):
    if isinstance(node, yaml.MappingNode):
        v = loader.construct_mapping(node, deep=True)
        v["_type"] = name.split("/")[-1].rsplit("-", 1)[0]
    elif isinstance(node, yaml.SequenceNode):
        v = loader.construct_sequence(node, deep=True)
    else:
        v = loader.construct_scalar(node)
    return v


Loader.add_multi_constructor("!", tag)
Loader.add_multi_constructor("tag:", tag)


def header(file):
    b = Path(file).read_bytes().split(b"\xd3BLK")[0].decode().splitlines()
    i = next(j for j, s in enumerate(b) if s.startswith("    wcs: !"))
    h = next(j for j in range(i + 1, len(b)) if b[j][:5].strip())
    return yaml.load("\n".join(x[4:] for x in b[i:h]), Loader=Loader)["wcs"]


def apply(node, v, transpose=False):
    if not node:
        return v
    typ = node["_type"]
    if typ == "compose":
        for t in node["forward"]:
            v = apply(t, v, transpose)
        return v
    if typ == "concatenate":
        j = 0
        result = []
        for t in node["forward"]:
            n = 2 if t["_type"] == "polynomial" else t.get("n_dims", 1)
            result.extend(apply(t, v[j : j + n], transpose))
            j += n
        assert j == len(v)
        return tuple(result)
    if typ == "remap_axes":
        return tuple(v[i] for i in node["mapping"])
    if typ == "identity":
        return v
    if typ == "shift":
        return (v[0] + node["offset"],)
    if typ == "scale":
        return (v[0] * node["factor"],)
    if typ == "constant":
        return (np.zeros_like(v[0]) + node["value"],)
    if typ == "divide":
        a, b = node["forward"]
        return tuple(
            x / y for x, y in zip(apply(a, v, transpose), apply(b, v, transpose))
        )
    if typ == "polynomial":
        assert node["domain"] == node["window"]
        c = np.asarray(node["coefficients"]["data"], float)
        return (np.polynomial.polynomial.polyval2d(*v, c.T if transpose else c),)
    if typ == "affine":
        m = np.array(node["matrix"]["data"], float)
        d = np.array(node["translation"]["data"], float)
        return tuple(sum(v[j] * m[i, j] for j in range(2)) + d[i] for i in range(2))
    if typ == "spherical_cartesian":
        if node["transform_type"] == "spherical_to_cartesian":
            ra, de = np.deg2rad(v)
            return np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)
        x, y, z = v
        a = np.rad2deg(np.arctan2(y, x))
        a = (a - node["wrap_lon_at"]) % 360 + node["wrap_lon_at"] - 360
        return a, np.rad2deg(np.arctan2(z, np.hypot(x, y)))
    if typ == "rotate_sequence_3d":
        assert node["rotation_type"] == "cartesian"
        v = list(v)
        for ang, axis in zip(node["angles"], node["axes_order"]):
            i = ("xyz".index(axis) + 1) % 3
            j = (i + 1) % 3
            a = np.deg2rad(ang)
            c, s = np.cos(a), np.sin(a)
            v[i], v[j] = v[i] * c + v[j] * s, -v[i] * s + v[j] * c
        return tuple(v)
    raise ValueError(typ)


def mapper(f, transpose=False):
    a = header(f)

    def transform(x, y):
        v = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float))
        for t in a["steps"]:
            v = apply(t.get("transform"), v, transpose)
        return v

    return transform
