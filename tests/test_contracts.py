import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest


ROOT = Path(os.environ.get('SKILL_ROOT', Path(__file__).resolve().parents[1])).resolve()
SKILLS = ROOT / 'skills'
SPEC = SKILLS / 'flow/harbinger/scripts/validate-spec.sh'
MESSAGE = SKILLS / 'utility/seal/scripts/validate-message.sh'
VALID = '''# Invite Spec
## Still to decide
### When does an invite expire? (R2)
## Will do
### R1 — Accept an invite
Opening the invite lets the guest join.
### R2 — Reject an expired invite
The guest cannot join, unlike R1.
'''


class Contracts(unittest.TestCase):
    def test_marketplace_discovery(self):
        expected = {'harbinger', 'cartographer', 'artificer', 'inquisitor',
                    'brainstorm', 'seal', 'reflect', 'sharpen', 'pathfinder'}
        for client, market in [('claude', '.claude-plugin'), ('codex', '.agents/plugins')]:
            with self.subTest(client=client):
                catalog = json.loads((ROOT / market / 'marketplace.json').read_text())
                plugin, = catalog['plugins']
                source = plugin['source']
                path = source if isinstance(source, str) else source['path']
                manifest = ROOT / path / f'.{client}-plugin/plugin.json'
                config = json.loads(manifest.read_text())
                self.assertEqual(config['name'], plugin['name'])
                found = []
                for group in config['skills']:
                    for entry in (ROOT / path / group).glob('*/SKILL.md'):
                        header = entry.read_text().split('---', 2)[1]
                        name = re.search(r'^name: (\S+)$', header, re.M)[1]
                        self.assertEqual(name, entry.parent.name)
                        self.assertRegex(header, r'(?m)^description: (?:\|\s+)?\w')
                        found.append(name)
                self.assertCountEqual(found, expected)

    def test_packaged_resources(self):
        # Generated document templates refer to future outputs, not bundled files.
        for doc in SKILLS.rglob('*.md'):
            if doc.name.endswith('-template.md'):
                continue
            text = doc.read_text()
            paths = re.findall(r'\]\(([^)]+)\)', text)
            paths += re.findall(r'(?:`|\s)((?:\.\./harbinger/)?(?:scripts|references)/[\w.-]+)', text)
            for path in paths:
                resource = (doc.parent / path).resolve()
                self.assertTrue(resource.is_relative_to(SKILLS) and resource.is_file(), (doc, path))

    def spec(self, text, valid, diagnostic=''):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'draft spec.md'
            path.write_bytes(text.encode())
            result = subprocess.run(['bash', str(SPEC), str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0 if valid else 1, result.stdout + result.stderr)
            self.assertIn(diagnostic or 'OK:', result.stdout)

    def test_two_requirements(self):
        self.spec(VALID, True)

    def test_windows_spec(self):
        self.spec(VALID.replace('\n', '\r\n'), True)

    def test_duplicate_requirement(self):
        self.spec(VALID.replace('### R2', '### R1'), False, 'duplicate requirement ID: R1')

    def test_ids_only_mentioned(self):
        self.spec(VALID.replace('### R', '### '), False, 'no requirement IDs')

    def test_bundled_example(self):
        example = SKILLS / 'flow/harbinger/references/spec-example.md'
        self.spec(example.read_text(), True)

    def message(self, text, valid):
        result = subprocess.run(['bash', str(MESSAGE), text], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0 if valid else 1, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def test_subject_limit_not_body(self):
        self.message('a' * 50 + '\n\n' + 'b' * 90, True)

    def test_windows_message_at_limit(self):
        self.message('a' * 50 + '\r\n\r\nBody', True)

    def test_subject_over_limit(self):
        self.message('a' * 51, False)

    def test_no_subject_in_error(self):
        self.assertNotIn('synthetic-title', self.message('synthetic-title' * 4, False))

    def test_forbidden_trailer(self):
        self.assertIn('Co-Authored-By', self.message('fix: avoid duplicates\n\ncO-aUTHORED-by: test', False))

    def test_trailer_mention_in_body(self):
        self.message('fix: clarify rules\n\nExplain Co-Authored-By: usage.', True)
