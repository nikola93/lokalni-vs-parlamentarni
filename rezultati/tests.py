from django.test import SimpleTestCase

from .podaci import LOKALNI_2025, LOKALNI_2026


class PodaciTests(SimpleTestCase):
    def test_presao_prag(self):
        presli = {o.naziv for o in LOKALNI_2026 + LOKALNI_2025 if o.presao_prag}
        self.assertEqual(presli, {
            'Aranđelovac', 'Bor', 'Kula', 'Sevojno', 'Zaječar', 'Mionica', 'Kosjerić',
        })

    def test_parl_izlaznost(self):
        aranđelovac = LOKALNI_2026[0]
        self.assertEqual(aranđelovac.parl_izlaznost, 74.80)


class IndexViewTests(SimpleTestCase):
    def test_renders_both_cycles(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Lokalni izbori 2026. → Parlamentarni 2026.')
        self.assertContains(response, 'Lokalni izbori 2025. → Parlamentarni 2026.')
        self.assertContains(response, '7 od 15')
        # Chart geometry must not be localized (CSS needs a decimal point).
        self.assertContains(response, 'left: 51.99%')
        self.assertContains(response, '51,99')
