# Changelog

## 1.8.0 (2026-12-18)

### Features

* Textures: relief, roughness and colour finer than the faces, baked into maps the GLB carries,
  with no added geometry (#57)
  * `unwrap` lays the meshes of a part, a group or an assembly in one atlas at one scale, by
    their shape, or with `by="build"` along the path a wire, sweep, loft, revolve or cylinder
    was built on
  * `pattern`: tileable, seeded patterns (`perlin`, `ridged`, `turbulence`, `cells`, `creases`,
    `strands`, `bubbles`, `stripes`) that combine like numbers; also a noise for `displace`
  * `texture`: a height (as a normal map), a colour ramp and a roughness ramp over one tile,
    worn with `material(texture=)`
  * Other formats keep the texture's mean colour, and `export` warns
* `material(coat=)`, a clear varnish from 0 to 1 (#57)
* A textures guide, for agents (`docs/guides/textures.md`) and on the site
* The documentation site at sand3d.sandflow.ai: start, guides and a reference page per family of verbs (#52)

### Fixes

* A boolean on closed solids that touch on a plane stays closed: when EXACT leaves it open,
  MANIFOLD is tried, and the edge names are kept (#68)
* `text()` shapes cursive Arabic and lays right-to-left runs in visual order (#59)
* USD export writes a transmissive look in its opacity as `opacity * (1 - 0.8 * transmission)`:
  a fully transmissive glass or water stays faintly visible (#62, fixes #35)
* In strict mode, `lay` raises before changing the mesh when a point misses the carrier (#60)
* `fill` sets its clearance at the surface the same way in every run (#53)

### Behaviour changes

* USDA files of transmissive looks change, by the opacity above
* A boolean that EXACT left open can come back closed, from MANIFOLD, with other faces
* `displace(coords="path")` no longer mirrors the angle past the fold of a profile that comes
  back on itself, such as a cup's inside
* The `pond` program changes geometry

Thanks to @andrealoy for the texture verbs, to @lmanhes for a quick unwrap of dense parts, and
to @BlackBuddle, @mlubbad, @Bhanubathini2002 and @iyuzhang for their contributions.

## 1.7.0 (2026-11-24)

### Features

* Organic modelling: implicit fields, deformers (`displace`, `bend`, `twist`, `taper`,
  `dent`, `blend`), seeded scatter, branching and phyllotaxis, `snap` and `lay` onto another
  surface, rooted blades and fur with `tufts`, colour functions, optical media, and task
  guides for nature (#44)
* Lights in lumens and lux, written by every export that can carry them (#43, fixes #38)
* A corner radius too large for its side is clamped with a warning, and a loft section that
  crosses itself says where (#42, fixes #41)
* `export` writes a trace of what was built beside the file (#31)
* A cut, hole or pocket that misses warns by default; strict mode raises (#36)
* `copy(ob, name=…)` names a copy, and the parts and joints it holds (#30)
* `facets` sets the segments of a full circle (#19)
* `export` writes `.ifc`, and names it for Revit's `.rvt` (#12)

### Fixes

* `export` says which meshes it writes (#47)
* Binary STL headers no longer start with `solid` (#45)
* Text files are read and written as UTF-8 (#34)
* An empty intersection warns (#18, fixes #14)
* A solid with a long name builds, and keeps its face and edge names (#20, fixes #13)

### Behaviour changes

* `facets(n)` also sets the steps along lofts and sweeps, and parts built under a fixed
  count are flat-shaded
* `snap` returns the outward normal
* Some published examples change topology, such as the spoon

Thanks to @BLTC-520, @usman7384, @Kaktusava, @wyddy7, @andrealoy, @dzyuan, @iyuzhang,
@abbigupta and @lmanhes for their contributions, and to @alaabenfatma for the review of #44.

## 1.6.3 (2026-11-06)

### Fixes

* A GLB holds only the root's tree, in metres: the rest of the scene no longer comes
  along, and a placed or mirrored root keeps its offset and its mirror (#11)

## 1.6.2 (2026-11-04)

### Fixes

* The README's images show on PyPI

## 1.6.1 (2026-11-04)

First public release of sand3d: profiles, solids, edits, frames, joints and an
assembly layer over Blender's `bpy`, with export to GLB, URDF, USD (`.usda`,
UsdPhysics), OBJ and STL. `pip install sand3d` brings the `bpy` its Python takes:
bpy 4.5 on Python 3.11, bpy 5.2 on Python 3.13. The API is described in
[docs/api.md](docs/api.md).
