"""Publication checks for importing research evidence with marked scans."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from ingest_passages import INPUT_DIR, ingest, make_passage, merge_passages


class IngestionTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        scan = self.root / 'assets' / 'leaf.webp'
        scan.parent.mkdir()
        scan.write_bytes(b'fixture leaf')
        self.species = {'bird': {'id': 'atlas-bird', 'page': 'bird.html'}}
        self.input = dict(
            record_id='bird-1801', taxon_ids=['bird'], authority_id='observer',
            author='A & B', title='Voyages', edition='London, 1801, p. 2.',
            original_passage='Le pigeon.', language='fr', translation='The pigeon.',
            translation_credit='Test translator', source_id='voyages-1801',
            publication_date=1801, printed_page='2', place_key='island',
            scan_url='https://example.org/edition/page/2', scan='./assets/leaf.webp',
            credit='Test collection', scan_sha256=sha256(scan.read_bytes()).hexdigest(),
            regions=[[0.1, 0.1, 0.25, 0.04]], novelty_status='known',
            evidence_type='Description', identification_argument='Heading and specimen number match.',
            summary='A & B describe the plumage.', discovery_page_ids=['later-book:0023'])

    def make(self, **changes):
        return make_passage({**self.input, **changes}, self.species, self.root)

    def test_preserves_source_distinctions_and_escapes_catalog_copy(self):
        record = self.make()
        self.assertEqual(record['species_ids'], ['atlas-bird'])
        self.assertEqual(record['catalog']['href'], './bird.html#bird-1801')
        self.assertEqual(record['catalog']['summary_html'], 'A &amp; B describe the plumage.')
        self.assertEqual(record['dossier_excerpt']['quote'], self.input['original_passage'])
        self.assertEqual(record['dossier_excerpt']['source_url'], self.input['scan_url'])
        self.assertEqual(record['research']['imported_evidence']['discovery_page_ids'], ['later-book:0023'])

    def test_manuscript_records_are_cited_by_folio_and_day(self):
        record = self.make(page_label='fol. 141r', date_label='17 Apr 1615')
        self.assertTrue(record['catalog']['heading_html'].endswith('</em>, fol. 141r'))
        self.assertEqual(record['catalog']['date_label'], '17 Apr 1615')
        self.assertEqual(record['dossier_excerpt']['page_label'], 'fol. 141r')
        self.assertEqual(record['authority_work']['label'], 'Voyages (1801), fol. 141r')
        self.assertTrue(self.make()['catalog']['heading_html'].endswith('</em>, p. 2'))

    def test_rejects_rejected_uncited_or_changed_material(self):
        for update, message in [
            ({'novelty_status': 'rejected'}, 'accepted'),
            ({'identification_argument': ''}, 'identification_argument'),
            ({'translation_credit': ' '}, 'translation credit'),
            ({'scan_sha256': '0' * 64}, 'recorded image'),
            ({'regions': [[0, .7, 1, .5]]}, 'outside'),
            ({'taxon_ids': ['unknown']}, 'taxon')]:
            with self.subTest(update=update), self.assertRaisesRegex(ValueError, message):
                self.make(**update)

    def test_stable_ids_duplicates_and_deliberate_edits(self):
        first = self.make()
        self.assertEqual(merge_passages([first], [first], set()), [first])
        corrected = self.make(original_passage='Le Pigeon.')
        with self.assertRaisesRegex(ValueError, 'differs'):
            merge_passages([first], [corrected], set())
        self.assertEqual(merge_passages([first], [corrected], {first['id']}), [corrected])
        with self.assertRaisesRegex(ValueError, 'same page'):
            merge_passages([first], [self.make(record_id='other-id')], set())
        with self.assertRaisesRegex(ValueError, 'duplicate ID'):
            merge_passages([], [first, first], set())
        hand_edited = deepcopy(first)
        del hand_edited['research']['imported_evidence']
        with self.assertRaisesRegex(ValueError, 'separately edited'):
            merge_passages([hand_edited], [first], {first['id']})

    def test_no_review_fields_are_required_or_published(self):
        record = self.make()
        self.assertNotIn('reviewed_by', record['research'])
        self.assertNotIn('reviewed_on', record['research'])
        without_status = {k: v for k, v in self.input.items() if k != 'novelty_status'}
        self.assertEqual(make_passage(without_status, self.species, self.root)['research']['novelty_status'], 'not_assessed')

    def test_published_records_match_inputs(self):
        self.assertGreater(ingest(sorted(INPUT_DIR.glob('*.json')), check=True), 0)


if __name__ == '__main__':
    unittest.main()
