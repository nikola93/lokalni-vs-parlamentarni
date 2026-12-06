from pathlib import Path

from django.core.management.base import BaseCommand
from django.template.loader import render_to_string

from rezultati.views import kontekst

STATIC = Path(__file__).resolve().parents[2] / 'static' / 'rezultati'


class Command(BaseCommand):
    help = 'Export the landing page as one self-contained HTML file (CSS and JS inlined).'

    def add_arguments(self, parser):
        parser.add_argument('izlaz', help='Path of the HTML file to write.')

    def handle(self, *args, **options):
        html = render_to_string('rezultati/index.html', {
            **kontekst(),
            'stil_css': (STATIC / 'stil.css').read_text(encoding='utf-8'),
            'tooltip_js': (STATIC / 'tooltip.js').read_text(encoding='utf-8'),
        })
        izlaz = Path(options['izlaz'])
        izlaz.parent.mkdir(parents=True, exist_ok=True)
        izlaz.write_text(html, encoding='utf-8')
        self.stdout.write(f'{izlaz} ({len(html.encode()):,} B)')
