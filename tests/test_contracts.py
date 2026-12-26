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
REVISION = SKILLS / 'flow/artificer/scripts/check-spec-revision.sh'
VALID = '''# Invite Spec
**Revision:** 1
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
            paths += re.findall(r'(?:`|\s)((?:\.\./[\w-]+/)?(?:scripts|references)/[\w.-]+)', text)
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

    def test_missing_revision(self):
        self.spec(VALID.replace('**Revision:** 1\n', ''), False, 'found 0')

    def test_repeated_revision(self):
        self.spec(VALID.replace('**Revision:** 1\n', '**Revision:** 1\n**Revision:** 2\n'), False, 'found 2')

    def test_zero_revision(self):
        self.spec(VALID.replace('**Revision:** 1', '**Revision:** 0'), False, 'at least 1')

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


class SpecRevision(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix='spec revision ')
        self.addCleanup(folder.cleanup)
        self.dir = Path(folder.name)
        self.path = self.dir / 'invite.md'
        self.revise(1)
        self.design(self.dir, 1)

    def revise(self, revision):
        self.path.write_text(f'# Invite Spec\n\n**Revision:** {revision}\n\n## Will do\n')

    def design(self, folder, revision, extra=''):
        (folder / 'design').mkdir(parents=True, exist_ok=True)
        (folder / 'design.md').write_text(
            f'# Invite\n\n- **Spec:** `{self.path}`\n- **Spec revision:** {revision}\n{extra}\n## Goal\n')
        (folder / 'design/T1.md').write_text(
            '# T1\n\n- **Design:** [Design index](../design.md)\n\n## Task Scope\n')

    def check(self, code, folder=None):
        handoff = (folder or self.dir) / 'design/T1.md'
        result = subprocess.run(['bash', str(REVISION), str(handoff)], capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout

    def test_matching_design(self):
        self.assertIn('ALLOWED', self.check(0))

    def test_spec_without_revision(self):
        self.path.write_text('# Invite Spec\n\n## Will do\n')
        self.check(0)

    def test_windows_files(self):
        self.revise(2)
        self.design(self.dir, 2)
        for file in (self.path, self.dir / 'design.md', self.dir / 'design/T1.md'):
            file.write_bytes(file.read_bytes().replace(b'\n', b'\r\n'))
        self.check(0)

    def test_revised_spec_asks(self):
        self.revise(3)
        output = self.check(3)
        self.assertIn('design is for spec revision 1; the spec is at revision 3', output)
        self.assertIn(f'Spec: {self.path}\n', output)

    def test_moved_design(self):
        self.design(self.dir / 'plans', 1)
        self.check(0, self.dir / 'plans')

    def test_pending_design(self):
        self.design(self.dir, 1, '- **Approval:** pending\n')
        self.assertIn('awaits approval', self.check(1))
        self.revise(2)
        self.check(1)

    def test_interrupted_replacement(self):
        (self.dir / 'design.md').unlink()
        self.assertIn('design.md', self.check(2))

    def test_invalid_revision(self):
        self.design(self.dir, 'N')
        self.check(2)
