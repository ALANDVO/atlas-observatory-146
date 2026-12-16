import pathlib, sys, subprocess, unittest
from contact_verify import check_contact_links


class TestContactVerification(unittest.TestCase):
    def test_alanvo_net_link_present(self):
        errors = check_contact_links()
        self.assertNotIn('Missing https://alanvo.net link in README', errors)

    def test_x_com_alanvoasi_link_present(self):
        errors = check_contact_links()
        self.assertNotIn('Missing https://x.com/alanvoasi link in README', errors)
