"""A faster unwrap lays the parts out as the slower one did: the small parts of bench_unwrap.py, against their UVs
recorded by the slower one (golden/unwrap-reference.npz), each corner within a millionth of the atlas."""
import unittest

import numpy as np
import sand3d as s3d
from sand3d import uvs

import bench_unwrap as bench


class UnwrapSpeed(unittest.TestCase):
    def test_the_parts_are_laid_as_before(self):
        reference = np.load(bench.REFERENCE)
        for name in bench.PARTS:
            with self.subTest(part=name):
                laid = bench.laid(name, True)[0]
                self.assertEqual(laid.shape, reference[name].shape)
                self.assertLess(float(np.abs(laid - reference[name]).max()), 1e-6)

    def test_closed_wedges_preserve_defect_across_seams(self):
        s3d.empty_scene()
        with s3d.facets(96):
            part = s3d.sphere("sphere", 100)
        surface = uvs._Surface(part, np.array((0., 1., 0.)))
        faces = list(range(len(surface.faces)))
        half = faces[:len(faces) // 2]
        self.assertGreaterEqual(len(half), 2048)
        closed = surface._closed_wedges()
        for seam in (set(), {x for l, t in surface.twin.items() if l < t and l % 11 == 0 for x in (l, t)}):
            surface.hard = seam
            surface._closed = None
            expected = [surface.defect(patch).hex() for patch in (faces, half)]
            surface._closed = closed
            self.assertEqual([surface.defect(patch).hex() for patch in (faces, half)], expected)


if __name__ == "__main__":
    unittest.main()
