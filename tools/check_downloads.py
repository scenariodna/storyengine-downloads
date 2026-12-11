#!/usr/bin/env python3
"""Check approved packages and prepare the exact website downloads. Standard library only."""
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]


def check_package(package, destination):
    filename = package['file']
    if pathlib.Path(filename).name != filename or not filename.endswith('.zip'):
        raise ValueError('Download filenames must be plain .zip names')
    source = ROOT / 'approved' / filename
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    if digest != package['sha256']:
        raise ValueError(f'{filename}: file differs from the approved record')
    if not re.fullmatch(r'\d+\.\d+\.\d+', package['version']):
        raise ValueError('Only stable versions belong in approved downloads')
    tests = []
    with tempfile.TemporaryDirectory() as tmp:
        folder = pathlib.Path(tmp)
        with zipfile.ZipFile(source) as archive:
            names = archive.namelist()
            if len(names) != len(set(names)):
                raise ValueError('Duplicate archive entries')
            for entry in archive.infolist():
                path = pathlib.PurePosixPath(entry.filename)
                if path.is_absolute() or '..' in path.parts or '\\' in entry.filename:
                    raise ValueError('Unsafe archive path')
                if (entry.external_attr >> 16) & 0o170000 == 0o120000:
                    raise ValueError('Archive links are not supported')
            if sum(e.file_size for e in archive.infolist()) > 20 * 1024 * 1024:
                raise ValueError('Package exceeds 20 MB uncompressed')
            if archive.testzip():
                raise ValueError('Damaged archive')
            archive.extractall(folder)
        skills = list(folder.rglob('SKILL.md'))
        if len(skills) != 1:
            raise ValueError('Each download must contain exactly one skill')
        skill = skills[0]
        content = skill.read_text(encoding='utf-8')
        if not content.startswith('---\n'):
            raise ValueError('Missing skill header')
        header = content.split('---', 2)[1]
        match = re.search(r'^name:\s*[\"\']?([^\"\'\n]+)', header, re.M)
        if not match or match.group(1).strip() != package['skill']:
            raise ValueError('Skill identity does not match approved record')
        if not re.search(r'^description:', header, re.M):
            raise ValueError('Missing skill description')
        release_path = skill.parent / 'release.json'
        if not release_path.is_file():
            raise ValueError('Missing release record')
        release = json.loads(release_path.read_text())
        if release.get('version') != package['version']:
            raise ValueError('Version does not match approved record')
        scripts = sorted((skill.parent / 'scripts').glob('test_*.py'))
        for extra in ('evals/static_checks.py', 'scripts/run_regression_tests.py'):
            if (skill.parent / extra).exists():
                scripts.append(skill.parent / extra)
        if not scripts:
            raise ValueError('No package tests found; review before adding a new skill')
        for test in scripts:
            result = subprocess.run([sys.executable, str(test)], cwd=skill.parent,
                                    capture_output=True, text=True, timeout=300)
            if result.returncode:
                raise RuntimeError(f'{filename}: {test.name}\n{result.stdout}\n{result.stderr}')
            tests.append(test.name)
    shutil.copyfile(source, destination / filename)
    return {**package, 'checks': 'passed', 'test_files': tests,
            'live_app_testing': 'not performed by these automated checks'}


def main():
    catalog = json.loads((ROOT / 'approved' / 'catalog.json').read_text())
    packages = catalog['packages']
    names = [p['file'] for p in packages]
    if len(set(names)) != len(names):
        raise ValueError('Duplicate download filenames')
    required = {'storyengine-integration-chatgpt.zip', 'storyengine-integration-claude.zip',
                'storyengine-inputs-claude.zip', 'storyengine-audit-gate-perplexity.zip'}
    if set(names) != required:
        raise ValueError('Each release must include all four website downloads')
    with tempfile.TemporaryDirectory(dir=ROOT) as temp:
        staging = pathlib.Path(temp)
        checked = [check_package(p, staging) for p in packages]
        (staging / 'versions.json').write_text(json.dumps({'packages': checked}, indent=2) + '\n')
        (staging / 'SHA256SUMS').write_text(''.join(f"{p['sha256']}  {p['file']}\n" for p in checked))
        lines = ['# Approved StoryEngine downloads', '',
                 'These files replace the download location, not the installed skills.', '',
                 '| Download | Version |', '| --- | --- |']
        lines += [f"| {p['label']} | {p['version']} |" for p in checked]
        lines += ['', 'File integrity, package identity and included test suites passed.',
                  'These checks do not certify live ChatGPT, Claude or Perplexity behavior.']
        (staging / 'release-notes.md').write_text('\n'.join(lines) + '\n')
        target = ROOT / 'dist'
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(staging, target)
    print(f"PASS: {len(checked)} downloads; {sum(len(p['test_files']) for p in checked)} test files")


if __name__ == '__main__':
    main()
