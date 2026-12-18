"""Exercise Zenodo recovery without network access or publication. HL3."""

from copy import deepcopy
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent/'PUBLICAR'))
with patch('requests.get', return_value=Mock(status_code=200, text='Test license')):
    from PackPublica.ZenodoPublisher import ZenodoPublisher


class ZenodoRecoveryTests(unittest.TestCase):
    def setUp(self):
        self.network = patch('requests.request', side_effect=AssertionError('Network forbidden in tests'))
        self.network.start()
        self.addCleanup(self.network.stop)
        self.environment = patch.dict(os.environ, {'ZENODO_RESUME_OWN_DRAFT': '1',
                                                  'ZENODO_ZIP': '1', 'PUBLICAR_PROJECT_NAME': 'UNIHOLOG'})
        self.environment.start()
        self.addCleanup(self.environment.stop)
        self.publisher = ZenodoPublisher(token='unused-test-token')
        self.metadata = {'title': 'UNIHOLOG', 'creators': [{'name': 'Victor Estrada Diaz'}],
                         'description': 'Description', 'doi': 'published-doi'}
        self.published = {'id': 100, 'conceptrecid': '10', 'owner': 9, 'state': 'done',
                          'submitted': True, 'metadata': deepcopy(self.metadata)}
        self.draft = {'id': 101, 'conceptrecid': '10', 'owner': 9, 'state': 'unsubmitted',
                      'submitted': False, 'metadata': {**self.metadata, 'doi': 'new-doi',
                                                      'prereserve_doi': {'doi': 'new-doi'},
                                                      'publication_date': '2026-10-20'}}
        self.files = [{'filename': 'MANIFEST_HASHES.txt', 'checksum': 'older-manifest'}]
        self.candidates = [deepcopy(self.draft)]
        self.hashes = {'MANIFEST_HASHES.txt': 'new-md5', 'UNIHOLOG_ES.zip': 'zip-md5'}
        self.publisher.client = Mock()
        self.publisher.client.get_deposition.side_effect = lambda identifier: deepcopy(
            self.published if identifier == 100 else self.draft)

        def request(method, endpoint, **kwargs):
            self.assertEqual(method, 'GET')
            if endpoint == 'deposit/depositions':
                self.assertEqual(kwargs['params'], {'status': 'draft', 'size': 25, 'page': 1})
                return deepcopy(self.candidates)
            self.assertEqual(endpoint, 'deposit/depositions/101/files')
            return deepcopy(self.files)

        self.publisher.client._request.side_effect = request

    def check(self):
        return self.publisher.assert_no_conflicting_draft(10, deposition_id=100, local_hashes=self.hashes)

    def test_resume_partial_upload_without_any_remote_mutation(self):
        self.assertEqual(self.check(), 101)
        self.assertEqual(self.publisher._resumed_draft_id, 101)
        self.publisher.client.delete_file.assert_not_called()
        self.publisher.client.upload_file.assert_not_called()
        self.publisher.client.publish_deposition.assert_not_called()

    def test_resume_empty_draft(self):
        self.files = []
        self.assertEqual(self.check(), 101)

    def test_no_draft_keeps_normal_new_version_path(self):
        self.candidates = []
        self.assertIsNone(self.check())
        self.publisher.client.get_deposition.assert_not_called()

    def test_publication_flow_selects_existing_draft_without_creating_another(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as directory:
            folder = Path(directory)
            state = {'conceptrecid': 10, 'deposition_id': 100, 'record_id': 100, 'files': {}}
            (folder/'zenodo_remoto.json').write_text(json.dumps(state), encoding='utf-8')
            self.publisher.prepare_local_publication_set = Mock(return_value=[])
            self.publisher.compute_local_hashes = Mock(return_value=self.hashes)
            self.publisher.fetch_remote_state = Mock(return_value=state)
            self.publisher._create_new_version = Mock(side_effect=AssertionError('Must reuse existing draft'))
            self.publisher._sync_draft_with_local = Mock(side_effect=RuntimeError('Test stops before uploads'))
            result = self.publisher.publish_from_state(pdf_dir=folder)
            self.assertFalse(result['published'])
            self.assertIn('Test stops before uploads', result['message'])
            self.publisher._create_new_version.assert_not_called()
            self.assertEqual(self.publisher._sync_draft_with_local.call_args.kwargs['new_deposition_id'], 101)
            self.publisher.client.publish_deposition.assert_not_called()

    def test_other_projects_keep_conflict_barrier_by_default(self):
        self.publisher.resume_own_draft = False
        with self.assertRaises(RuntimeError):
            self.check()

    def test_multiple_drafts_are_not_selected_arbitrarily(self):
        self.candidates.append({**self.draft, 'id': 102})
        with self.assertRaises(RuntimeError):
            self.check()

    def test_owner_concept_state_and_identity_are_required(self):
        original = deepcopy(self.draft)
        for change in ({'owner': 99}, {'owner': None}, {'conceptrecid': 20},
                       {'state': 'done'}, {'submitted': True}, {'id': 100}):
            with self.subTest(change=change):
                self.draft = {**original, **change}
                with self.assertRaises(RuntimeError):
                    self.check()
        self.draft = original

    def test_modified_metadata_is_not_overwritten(self):
        for key, value in (('title', 'Other work'), ('description', 'Manual draft notes'),
                           ('creators', [{'name': 'Other author'}])):
            with self.subTest(key=key):
                self.draft['metadata'] = {**self.metadata, key: value}
                with self.assertRaises(RuntimeError):
                    self.check()

    def test_unexpected_or_unverifiable_files_block_resume(self):
        for files in ([{'filename': 'manual-notes.txt'}], {}, [{'filename': None}],
                      [{'filename': 'MANIFEST_HASHES.txt'}]*2):
            with self.subTest(files=files):
                self.files = files
                with self.assertRaises(RuntimeError):
                    self.check()

    def test_new_unexpected_file_after_selection_is_not_deleted(self):
        self.check()
        self.publisher.client.list_files.return_value = [{'filename': 'manual-notes.txt', 'id': 'keep'}]
        with self.assertRaises(RuntimeError), tempfile.TemporaryDirectory(dir=ROOT) as directory:
            self.publisher._sync_draft_with_local(101, Path(directory), self.hashes)
        self.publisher.client.delete_file.assert_not_called()
        self.publisher.client.upload_file.assert_not_called()

    def test_zip_names_are_stable_and_foreign_packages_are_preserved(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as directory:
            folder = Path(directory)
            (folder/'ES_example.pdf').write_bytes(b'PDF test fixture')
            (folder/'uniholog_ES.zip').write_bytes(b'obsolete generated package')
            (folder/'OTHER_ES.zip').write_bytes(b'foreign package')
            self.publisher.build_language_zips(folder)
            self.assertEqual({p.name for p in folder.glob('*.zip')}, {'UNIHOLOG_ES.zip', 'OTHER_ES.zip'})
            before = (folder/'UNIHOLOG_ES.zip').read_bytes()
            self.publisher.build_language_zips(folder)
            self.assertEqual(before, (folder/'UNIHOLOG_ES.zip').read_bytes())
            self.assertEqual((folder/'OTHER_ES.zip').read_bytes(), b'foreign package')


if __name__ == '__main__':
    unittest.main()
