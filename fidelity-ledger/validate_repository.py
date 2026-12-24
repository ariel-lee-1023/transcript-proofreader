#!/usr/bin/env python3
"""Validate the existing repository shape; preserve upstream diagnostics verbatim.

Usage: python3 fidelity-ledger/validate_repository.py [--book-tools /path/to/Books-to-Skill-Refs]
The upstream path enables the full book/reference/budget and injection scans.
Acceptance checks cover fixture structure only. They never run a model or play audio.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys


FROZEN_SUITE_SHA256 = 'e95aea114c1fd90a8348948ccca63b5a280d1139193cab30a0ca9120a977e086'


def unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f'duplicate JSON key {key!r}')
        obj[key] = value
    return obj


def check_acceptance(ledger):
    """Protect the original bytes and check the two text partitions and grader key."""
    frozen = (ledger / 'acceptance-suite.json').read_bytes()
    if hashlib.sha256(frozen).hexdigest() != FROZEN_SUITE_SHA256:
        raise ValueError('frozen acceptance-suite.json changed')
    original = json.loads(frozen)['tasks']
    suite = json.loads((ledger / 'acceptance-suite-workflow.json').read_text(encoding='utf-8'),
                       object_pairs_hook=unique_keys)
    rubric = json.loads((ledger / 'workflow-rubric.json').read_text(encoding='utf-8'),
                        object_pairs_hook=unique_keys)

    def text(value):
        return isinstance(value, str) and bool(value.strip())

    if (not isinstance(suite, dict) or suite.get('version') != 2
            or suite.get('defined_before_extraction') is not True
            or not all(text(suite.get(k)) for k in ('scope', 'baseline_prompt'))
            or not isinstance(suite.get('tasks'), list) or not isinstance(rubric, dict)):
        raise ValueError('invalid workflow v2 header, tasks or rubric')
    ids = set()
    frozen_ids = {t['id'] for t in original}
    groups = {t['group']: 'frozen' for t in original}
    phases = {'development': [], 'final': []}
    kinds = {'apply', 'inapplicable', 'disagreement', 'unsupported'}
    fields = ('id', 'kind', 'group', 'partition', 'prompt')
    for task in suite['tasks']:
        if not isinstance(task, dict) or not all(text(task.get(k)) for k in fields):
            raise ValueError('workflow task needs nonempty id, kind, group, partition and prompt')
        key, phase, group = task['id'], task['partition'], task['group']
        if key in ids or key in frozen_ids:
            raise ValueError(f'duplicate or frozen task ID {key}')
        ids.add(key)
        if phase not in phases or task['kind'] not in kinds:
            raise ValueError(f'{key}: unknown partition or kind')
        if groups.setdefault(group, phase) != phase:
            raise ValueError(f'{key}: scenario group crosses partitions or reuses a frozen group')
        if type(task.get('references_required')) is not bool:
            raise ValueError(f'{key}: references_required must be boolean')
        for label, mapping in [('criteria', task.get('criteria')), ('rubric', rubric.get(key))]:
            if (not isinstance(mapping, dict) or set(mapping) != {'c1', 'c2'}
                    or not all(text(v) for v in mapping.values())):
                raise ValueError(f'{key}: {label} needs nonempty c1 and c2')
        if task.get('qualification_criteria') != ['c2']:
            raise ValueError(f'{key}: c2 must be the qualification criterion')
        phases[phase].append(task)
    if ids != set(rubric):
        raise ValueError('workflow rubric IDs must match workflow task IDs')
    for phase, tasks in phases.items():
        if {t['kind'] for t in tasks} != kinds or not any(t['references_required'] for t in tasks):
            raise ValueError(f'{phase}: need all four kinds and a reference-dependent task')
        prefix = 'wf-dev-' if phase == 'development' else 'wf-final-'
        required = {f'{prefix}{n:02d}' for n in range(1, 8)}
        if not required <= {t['id'] for t in tasks}:
            raise ValueError(f'{phase}: missing a documented workflow case')


def check(root, book_tools=None):
    errors = []
    try:
        check_acceptance(root / 'fidelity-ledger')
    except (OSError, ValueError) as exc:
        errors.append(f'Acceptance fixtures: {exc}')
    for rel in ('SKILL.md', 'AGENTS.md', 'README.md', 'LICENSE', '.gitignore',
                'references/ariel-experience-based-speaker-patterns/liu-zhongjing-confusion-patterns.md', 'fidelity-ledger/source-manifest.json'):
        if not (root / rel).is_file():
            errors.append('Missing ' + rel)
    core = (root / 'SKILL.md').read_text()
    if not re.match(r'\A---\nname: transcript-proofreader\ndescription: .+\n---\n', core):
        errors.append('Invalid skill name/frontmatter')
    alias = root / '.agents/skills/transcript-proofreader'
    if not alias.is_symlink() or alias.readlink().as_posix() != '../..' or alias.resolve() != root:
        errors.append('Discovery alias must be a relative symlink to canonical root')
    refs = sorted((root / 'references').glob('reference-*.md'))
    if len(refs) != 3:
        errors.append('Expected the existing three canonical book references')
    for ref in refs:
        if ref.relative_to(root).as_posix() not in core:
            errors.append('Unrouted reference: ' + ref.name)
    experience_dir = root / 'references/ariel-experience-based-speaker-patterns'
    if (root / 'liu-zhongjing-confusion-patterns.md').exists():
        errors.append('Obsolete root experience-table copy remains')
    if sorted(p.name for p in experience_dir.iterdir()) != ['liu-zhongjing-confusion-patterns.md']:
        errors.append('Unexpected contents in the user-requested experience folder')
    if 'references/ariel-experience-based-speaker-patterns/liu-zhongjing-confusion-patterns.md' not in core:
        errors.append('Experience table is not routed from the core')
    companion = (root / 'references/ariel-experience-based-speaker-patterns/liu-zhongjing-confusion-patterns.md').read_text()
    rows = [int(n) for n in re.findall(r'^\|\s*(\d+)\s*\|', companion, re.M)]
    if rows[:45] != list(range(1, 46)) or rows != list(range(1, len(rows) + 1)):
        errors.append('Experience rows must retain IDs 1–45 and append consecutive unique IDs')
    if "Compiled from experience by: Ariel Lee" not in companion:
        errors.append('Missing experience authorship')
    checked = []
    for path in root.rglob('*.md'):
        if '.git' in path.parts or '.agents' in path.parts:
            continue
        # Check explicit local Markdown targets, not code paths or external URLs.
        text = re.sub(r'```.*?```', '', path.read_text(), flags=re.S)
        for target in re.findall(r'\]\(([^)]+)\)', text):
            if target.startswith(('http:', 'https:', 'mailto:', '#')):
                continue
            target = target.split('#', 1)[0]
            if target and not (path.parent / target).exists():
                errors.append(f'{path.relative_to(root)}: broken link {target}')
        checked.append(path.relative_to(root).as_posix())
    runtime = [root/'SKILL.md', *refs, root/'references/ariel-experience-based-speaker-patterns/liu-zhongjing-confusion-patterns.md']
    report = {'errors': errors, 'checked_markdown_files': sorted(checked),
              'experience_rows': len(rows), 'discovery': str(alias.relative_to(root)),
              'runtime_sha256': {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in runtime},
              'upstream_status': 'not_run', 'scans': {}, 'behavioral_acceptance': 'unrun'}
    if book_tools:
        cmd = [sys.executable, str(book_tools/'tools/validate_library.py'), str(root), '--layout', 'published-repo', '--json']
        proc = subprocess.run(cmd, text=True, capture_output=True)
        try:
            raw = json.loads(proc.stdout)
        except (ValueError, TypeError):
            errors.append('Upstream validator did not produce valid JSON: ' + proc.stderr)
            return report
        report['validator_sha256'] = hashlib.sha256((book_tools/'tools/validate_library.py').read_bytes()).hexdigest()
        report['upstream_raw'] = raw
        report['upstream_exit_code'] = proc.returncode
        allowed_error = 'references/ariel-experience-based-speaker-patterns/ — references/ holds one flat reference file per book; no per-book folders'
        allowed_warnings = set()
        deviations = []
        for issue in raw.get('errors', []):
            if issue == allowed_error:
                deviations.append(issue)
            else:
                errors.append('Upstream: ' + issue)
        for issue in raw.get('warnings', []):
            if issue in allowed_warnings:
                deviations.append(issue)
            else:
                errors.append('Unresolved upstream warning: ' + issue)
        report['accepted_user_requested_layout_deviations'] = deviations
        report['upstream_status'] = 'user_requested_layout_exception' if deviations else 'pass'
        if proc.returncode and not raw.get('errors'):
            errors.append('Unexplained upstream nonzero exit')
        for key, path in [('core', root/'SKILL.md'), ('references', root/'references'), ('experience', root/'references/ariel-experience-based-speaker-patterns/liu-zhongjing-confusion-patterns.md')]:
            scan = subprocess.run([sys.executable, str(book_tools/'tools/scan_generated_skill.py'), str(path), '--json', '--strict'], text=True, capture_output=True)
            try:
                report['scans'][key] = json.loads(scan.stdout)
            except ValueError:
                errors.append('Invalid scan output for ' + key)
            if scan.returncode:
                errors.append('Instruction scan failed for ' + key)
    return report


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--book-tools', type=Path)
    args = ap.parse_args()
    result = check(Path(__file__).resolve().parents[1], args.book_tools)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(bool(result['errors']))
