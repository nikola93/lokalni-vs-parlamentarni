"""Local election results (from the shared Google Sheets) next to the
2026 parliamentary results per municipality (RIK, get_results endpoint,
election_round=680072, snapshot 05.11.2026 12:45, all stations processed).

For local elections the student list value is the main list against SNS
taken from the sheets.

All percentages are in percent points. RIK percentages are computed against
everyone who voted (invalid ballots included).
"""
from dataclasses import dataclass

RIK_IZVOR = 'https://www.rik.parlament.gov.rs/542645/rezultati/'
RIK_PRESEK = '05.11.2026. u 12:45'
PRAG = 50.0


@dataclass(frozen=True)
class Opstina:
    naziv: str
    rik_id: int
    lok_sns: float
    lok_studenti: float
    lok_izlaznost: float
    parl_sns: float
    parl_studenti: float
    parl_sps: float
    birac: int
    glasalo: int

    @property
    def parl_izlaznost(self):
        return round(self.glasalo / self.birac * 100, 2)

    @property
    def delta_sns(self):
        return round(self.parl_sns - self.lok_sns, 2)

    @property
    def delta_studenti(self):
        return round(self.parl_studenti - self.lok_studenti, 2)

    @property
    def delta_izlaznost(self):
        return round(self.parl_izlaznost - self.lok_izlaznost, 2)

    @property
    def presao_prag(self):
        """Student list is above 50% now and was not on the local elections."""
        return self.parl_studenti > PRAG and self.lok_studenti <= PRAG


LOKALNI_2026 = [
    Opstina("Aranđelovac", rik_id=89, lok_sns=50.12, lok_studenti=46.08, lok_izlaznost=70.57,
            parl_sns=42.49, parl_studenti=51.99, parl_sps=2.41,
            birac=36737, glasalo=27479),
    Opstina("Bajina Bašta", rik_id=113, lok_sns=52.37, lok_studenti=40.33, lok_izlaznost=74.82,
            parl_sns=45.81, parl_studenti=48.90, parl_sps=2.32,
            birac=20939, glasalo=16353),
    Opstina("Bor", rik_id=102, lok_sns=48.17, lok_studenti=39.76, lok_izlaznost=68.15,
            parl_sns=40.64, parl_studenti=53.87, parl_sps=2.65,
            birac=37759, glasalo=27096),
    Opstina("Kladovo", rik_id=103, lok_sns=70.63, lok_studenti=26.16, lok_izlaznost=54.07,
            parl_sns=59.40, parl_studenti=34.74, parl_sps=3.03,
            birac=20579, glasalo=11960),
    Opstina("Knjaževac", rik_id=108, lok_sns=55.73, lok_studenti=32.22, lok_izlaznost=71.13,
            parl_sns=51.63, parl_studenti=41.59, parl_sps=2.74,
            birac=22019, glasalo=16361),
    Opstina("Kula", rik_id=41, lok_sns=49.49, lok_studenti=47.53, lok_izlaznost=71.62,
            parl_sns=41.71, parl_studenti=52.37, parl_sps=1.39,
            birac=32634, glasalo=24309),
    Opstina("Lučani", rik_id=123, lok_sns=60.33, lok_studenti=32.91, lok_izlaznost=79.02,
            parl_sns=46.34, parl_studenti=47.41, parl_sps=3.02,
            birac=14494, glasalo=11788),
    Opstina("Majdanpek", rik_id=104, lok_sns=63.26, lok_studenti=18.90, lok_izlaznost=62.37,
            parl_sns=49.47, parl_studenti=44.70, parl_sps=2.11,
            birac=14895, glasalo=10005),
    Opstina("Sevojno", rik_id=111, lok_sns=49.60, lok_studenti=44.85, lok_izlaznost=76.65,
            parl_sns=40.32, parl_studenti=55.25, parl_sps=1.87,
            birac=5427, glasalo=4447),
    Opstina("Smederevska Palanka", rik_id=79, lok_sns=56.53, lok_studenti=28.48, lok_izlaznost=64.46,
            parl_sns=47.02, parl_studenti=47.22, parl_sps=2.09,
            birac=38549, glasalo=26891),
]

LOKALNI_2025 = [
    Opstina("Zaječar", rik_id=107, lok_sns=47.13, lok_studenti=34.23, lok_izlaznost=54.20,
            parl_sns=42.45, parl_studenti=51.32, parl_sps=2.79,
            birac=46121, glasalo=31287),
    Opstina("Negotin", rik_id=105, lok_sns=69.28, lok_studenti=24.00, lok_izlaznost=45.10,
            parl_sns=55.60, parl_studenti=37.35, parl_sps=3.66,
            birac=34671, glasalo=18665),
    Opstina("Mionica", rik_id=74, lok_sns=52.09, lok_studenti=41.00, lok_izlaznost=74.50,
            parl_sns=43.27, parl_studenti=51.36, parl_sps=2.57,
            birac=10550, glasalo=8138),
    Opstina("Sečanj", rik_id=25, lok_sns=63.60, lok_studenti=34.00, lok_izlaznost=64.00,
            parl_sns=52.08, parl_studenti=42.13, parl_sps=1.64,
            birac=10013, glasalo=7199),
    Opstina("Kosjerić", rik_id=114, lok_sns=49.23, lok_studenti=48.54, lok_izlaznost=84.17,
            parl_sns=35.30, parl_studenti=57.42, parl_sps=3.58,
            birac=8707, glasalo=7199),
]

CIKLUSI = [
    {
        'slug': 'lokalni-2026',
        'naslov': 'Lokalni izbori 2026. → Parlamentarni 2026.',
        'lokalni': 'Lokalni 2026.',
        'opstine': LOKALNI_2026,
    },
    {
        'slug': 'lokalni-2025',
        'naslov': 'Lokalni izbori 2025. → Parlamentarni 2026.',
        'lokalni': 'Lokalni 2025.',
        'opstine': LOKALNI_2025,
    },
]
