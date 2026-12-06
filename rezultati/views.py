from django.shortcuts import render

from .podaci import CIKLUSI, PRAG, RIK_IZVOR, RIK_PRESEK


def _bucica(klasa, lok, parl):
    """Geometry for one dumbbell on a 0-100 axis (values are CSS percentages)."""
    return {
        'klasa': klasa,
        'lok': lok,
        'parl': parl,
        'od': min(lok, parl),
        'sirina': abs(parl - lok),
        'oznaka': 'levo' if parl < lok else 'desno',
    }


def index(request):
    return render(request, 'rezultati/index.html', kontekst())


def kontekst():
    ciklusi = []
    sve = []
    for ciklus in CIKLUSI:
        opstine = sorted(ciklus['opstine'], key=lambda o: o.parl_studenti, reverse=True)
        sve.extend(opstine)
        redovi = [
            {
                'o': o,
                'trake': [
                    _bucica('sns', o.lok_sns, o.parl_sns),
                    _bucica('stu', o.lok_studenti, o.parl_studenti),
                ],
            }
            for o in opstine
        ]
        ciklusi.append({
            **ciklus,
            'redovi': redovi,
            'presli': sum(o.presao_prag for o in opstine),
        })

    return {
        'ciklusi': ciklusi,
        'ukupno': len(sve),
        'presli': sum(o.presao_prag for o in sve),
        'sns_manje': sum(o.delta_sns < 0 for o in sve),
        'prosek_sns': sum(o.delta_sns for o in sve) / len(sve),
        'veca_izlaznost': sum(o.delta_izlaznost > 0 for o in sve),
        'prag': PRAG,
        'rik_izvor': RIK_IZVOR,
        'rik_presek': RIK_PRESEK,
    }
