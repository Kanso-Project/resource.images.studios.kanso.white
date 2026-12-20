"""Validation tests for resource.images.studios.kanso.white."""
import os
import unittest
import xml.etree.ElementTree as ET

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
PNG_MAGIC = b'\x89PNG\r\n\x1a\n'


class TestStudioPack(unittest.TestCase):
    def test_addon_xml_and_info_xml(self):
        root = ET.parse(os.path.join(REPO_ROOT, 'addon.xml')).getroot()
        self.assertEqual(root.attrib.get('id'), 'resource.images.studios.kanso.white')
        self.assertRegex(root.attrib.get('version') or '', r'^\d+\.\d+\.\d+$')
        ext = root.find("./extension[@point='kodi.resource.images']")
        self.assertIsNotNone(ext)
        self.assertEqual(ext.attrib.get('type'), 'studios')
        ET.parse(os.path.join(REPO_ROOT, 'info.xml'))

    def test_resources_present_valid_png_and_zero_case_collisions(self):
        res_dir = os.path.join(REPO_ROOT, 'resources')
        files = sorted(fn for fn in os.listdir(res_dir) if os.path.isfile(os.path.join(res_dir, fn)))
        self.assertGreaterEqual(len(files), 494)
        self.assertTrue(all(fn.endswith('.png') for fn in files))
        self.assertEqual(
            len({fn.lower() for fn in files}),
            len(files),
            'Case-insensitive filename collision detected in studio resources',
        )
        for fn in files:
            with open(os.path.join(res_dir, fn), 'rb') as fh:
                self.assertEqual(fh.read(8), PNG_MAGIC, f'Invalid PNG header: {fn}')

        sibling_res = os.path.join(os.path.dirname(REPO_ROOT), 'resource.images.studios.kanso.coloured', 'resources')
        if os.path.isdir(sibling_res):
            sibling_files = sorted(fn for fn in os.listdir(sibling_res) if fn.endswith('.png'))
            self.assertEqual(files, sibling_files, 'White and coloured studio packs must have 100% filename parity')
