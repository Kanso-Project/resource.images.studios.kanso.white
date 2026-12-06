"""Validation tests for resource.images.studios.kanso.white."""
import os
import unittest
import xml.etree.ElementTree as ET

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))


class TestStudioPack(unittest.TestCase):
    def test_addon_xml_and_info_xml(self):
        root = ET.parse(os.path.join(REPO_ROOT, 'addon.xml')).getroot()
        self.assertEqual(root.attrib.get('id'), 'resource.images.studios.kanso.white')
        self.assertEqual(root.attrib.get('version'), '1.0.0')
        ext = root.find("./extension[@point='kodi.resource.images']")
        self.assertIsNotNone(ext)
        self.assertEqual(ext.attrib.get('type'), 'studios')
        ET.parse(os.path.join(REPO_ROOT, 'info.xml'))

    def test_resources_present_and_png_only(self):
        res_dir = os.path.join(REPO_ROOT, 'resources')
        files = [fn for fn in os.listdir(res_dir) if os.path.isfile(os.path.join(res_dir, fn))]
        self.assertGreaterEqual(len(files), 180)
        self.assertTrue(all(fn.endswith('.png') for fn in files))
