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
        expected = {'harbinger', 'alchemist', 'cartographer', 'artificer', 'inquisitor', 'overseer',
                    'brainstorm', 'seal', 'reflect', 'sharpen', 'pathfinder'}
        catalog = json.loads((ROOT / '.omp-plugin/marketplace.json').read_text())
        plugin, = catalog['plugins']
        # OMP honors catalog skill paths only when the source is exactly './'.
        self.assertEqual(plugin['source'], './')
        found = []
        for group in plugin['skills']:
            for entry in (ROOT / group).glob('*/SKILL.md'):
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
            path = Path(folder) / 'spec-guest invite-1.md'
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

    def test_bundled_examples(self):
        for example in ('harbinger/references/spec-example.md',
                        'alchemist/references/change-spec-example.md'):
            self.spec((SKILLS / 'flow' / example).read_text(), True)

    def test_spec_name_without_revision(self):
        with tempfile.TemporaryDirectory() as folder:
            for name in ('spec-invite.md', 'spec-invite-0.md', 'spec-1.md', 'invite-1.md', 'spec-invite-1.spec'):
                path = Path(folder) / name
                path.write_text(VALID)
                result = subprocess.run(['bash', str(SPEC), str(path)], capture_output=True, text=True)
                self.assertEqual(result.returncode, 1, name)
                self.assertIn('expected a name like', result.stdout)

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
        self.plan = self.dir / 'design-invite-1'
        self.design(self.plan, self.spec('spec-invite-1.md'))

    def spec(self, name):
        path = self.dir / name
        path.write_text('# Invite Spec\n\n## Will do\n')
        return path

    def design(self, folder, spec, extra=''):
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'design.md').write_text(f'# Invite\n\n- **Spec:** `{spec}`\n{extra}\n## Goal\n')
        template = SKILLS / 'flow/cartographer/references/task-handoff-template.md'
        (folder / 'T1.md').write_text(template.read_text())

    def check(self, code, folder=None):
        handoff = (folder or self.plan) / 'T1.md'
        result = subprocess.run(['bash', str(REVISION), str(handoff)], capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout

    def test_matching_design(self):
        self.assertIn('ALLOWED', self.check(0))

    def test_latest_design_with_older_revisions(self):
        current = self.dir / 'design-invite-2'
        self.design(current, self.spec('spec-invite-2.md'))
        self.assertIn('matches spec revision 2', self.check(0, current))
        self.assertIn('design is for spec revision 1', self.check(3))

    def test_similarly_named_spec(self):
        self.spec('spec-invite-list-7.md')
        self.check(0)

    def test_windows_files(self):
        current = self.dir / 'design-invite-2'
        self.design(current, self.spec('spec-invite-2.md'))
        for file in (current / 'design.md', current / 'T1.md'):
            file.write_bytes(file.read_bytes().replace(b'\n', b'\r\n'))
        self.check(0, current)

    def test_revised_spec_asks(self):
        self.spec('spec-invite-9.md')
        latest = self.spec('spec-invite-10.md')
        output = self.check(3)
        self.assertIn('design is for spec revision 1; the spec is at revision 10', output)
        self.assertIn(f'Spec: {latest}\n', output)

    def test_spec_with_another_name(self):
        for feature, name in (('party', 'party.md'), ('picnic', 'spec-picnic.md')):
            plan = self.dir / f'design-{feature}-1'
            self.design(plan, self.spec(name))
            self.check(0, plan)
            latest = self.spec(f'spec-{feature}-2.md')
            self.assertIn(f'Spec: {latest}\n', self.check(3, plan))

    def test_missing_spec(self):
        (self.dir / 'spec-invite-1.md').unlink()
        self.assertIn('cannot read file', self.check(2))

    def test_moved_design(self):
        moved = self.dir / 'plans' / self.plan.name
        self.design(moved, self.dir / 'spec-invite-1.md')
        self.check(0, moved)

    def test_pending_design(self):
        pending = self.dir / 'design-invite-2'
        self.design(pending, self.spec('spec-invite-2.md'), '- **Approval:** pending\n')
        self.assertIn('awaits approval', self.check(1, pending))
        self.assertIn('design is for spec revision 1', self.check(3))
        self.spec('spec-invite-3.md')
        self.check(1, pending)

    def test_interrupted_replacement(self):
        (self.plan / 'design.md').unlink()
        self.assertIn('design.md', self.check(2))
