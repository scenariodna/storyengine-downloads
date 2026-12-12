#!/usr/bin/env python3
"""Portable, append-only research workbook and dated HTML report exports. Stdlib only."""
import argparse
import base64
import copy
import hashlib
import html
import json
import re
import uuid
import zipfile
from datetime import datetime
from pathlib import Path

KINDS = ('sources', 'evidence', 'hypotheses', 'passes', 'findings', 'actions')
PREFIXES = dict(zip(KINDS, ('S', 'E', 'H', 'P', 'F', 'A')))
STATUSES = {'supported', 'qualified', 'open', 'challenged', 'withdrawn', 'needs_review', 'complete'}
VERIFICATION_STATES = {'unverified', 'provider_reported', 'unavailable', 'checked'}


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write(path, data, exclusive=False):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x' if exclusive else 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')


def check_date(value):
    datetime.fromisoformat(value.replace('Z', '+00:00'))
    return value


def create(title, question, date):
    return {'schema_version': 1, 'workbook_id': str(uuid.uuid4()), 'title': title,
            'question': question, 'created': check_date(date), 'revision': 0, 'events': []}


def materialize(book):
    if book.get('schema_version') != 1:
        raise ValueError('Unsupported workbook schema')
    records = {k: {} for k in KINDS}
    for n, event in enumerate(book['events'], 1):
        if event['revision'] != n:
            raise ValueError('History revision gap')
        for change in event['changes']:
            kind, record = change['kind'], change['record']
            target = records[kind]
            exists = record['id'] in target
            if change['operation'] == 'add' and exists:
                raise ValueError('Duplicate record ID in history')
            if change['operation'] == 'revise' and not exists:
                raise ValueError('Revision of missing record')
            target[record['id']] = copy.deepcopy(record)
        validate_records(records)
    if book['revision'] != len(book['events']):
        raise ValueError('Revision does not match history')
    return records


def validate_records(records):
    all_ids = {rid for values in records.values() for rid in values}
    for kind, values in records.items():
        for rid, record in values.items():
            if not re.fullmatch(PREFIXES[kind] + r'\d{3,}', rid):
                raise ValueError('Invalid stable ID: ' + rid)
            if not isinstance(record.get('text'), str) or not record['text'].strip():
                raise ValueError('Each record needs text: ' + rid)
            if record.get('status', 'open') not in STATUSES:
                raise ValueError('Invalid status: ' + rid)
            verification = record.get('verification', {})
            if not isinstance(verification, dict) or verification.get('status', 'unverified') not in VERIFICATION_STATES:
                raise ValueError('Invalid verification record: ' + rid)
            if verification.get('status') == 'checked':
                for field in ('checked_by', 'checked_at', 'locator', 'scope'):
                    if not isinstance(verification.get(field), str) or not verification[field].strip():
                        raise ValueError('Checked verification needs ' + field + ': ' + rid)
                check_date(verification['checked_at'])
            if not isinstance(record.get('refs', []), list):
                raise ValueError('refs must be an array')
            if any(x not in all_ids or x == rid for x in record.get('refs', [])):
                raise ValueError('Missing or self reference: ' + rid)
            if kind == 'evidence' and not any(x in records['sources'] for x in record.get('refs', [])):
                raise ValueError('Evidence needs a source reference: ' + rid)
            if kind == 'findings' and record.get('status') in ('supported', 'qualified'):
                if not any(x in records['evidence'] for x in record.get('refs', [])):
                    raise ValueError('Report finding needs evidence: ' + rid)
            if kind == 'passes' and record.get('origin') not in ('StoryEngine', 'host', 'researcher'):
                raise ValueError('Pass needs an explicit origin')
            if record.get('url') and not re.match(r'https?://', record['url']):
                raise ValueError('Source URL must use http or https')
            if record.get('image_data'):
                if kind != 'sources' or not record.get('image_inspected') or not record.get('image_caption'):
                    raise ValueError('Images need an inspected source and caption')
                match = re.fullmatch(r'data:image/(png|jpeg|webp);base64,([A-Za-z0-9+/=\s]+)', record['image_data'])
                if not match:
                    raise ValueError('Use an embedded PNG, JPEG or WebP original')
                raw = base64.b64decode(match[2], validate=True)
                if len(raw) > 10_000_000:
                    raise ValueError('Image exceeds 10 MB')
                if not (raw.startswith(b'\x89PNG\r\n\x1a\n') or raw.startswith(b'\xff\xd8\xff') or (raw[:4] == b'RIFF' and raw[8:12] == b'WEBP')):
                    raise ValueError('Invalid image bytes')


def apply(book, packet):
    """Return a new book; never mutate the caller's earlier revision."""
    records = materialize(book)
    if packet['expected_revision'] != book['revision']:
        raise ValueError('Stale revision; open the latest workbook before adding research')
    check_date(packet['date'])
    if not packet.get('summary') or not packet.get('changes'):
        raise ValueError('Each pass needs a change summary and records')
    changes, changed, explicit = [], set(), set()
    for change in packet['changes']:
        kind = change['kind']
        if kind not in KINDS:
            raise ValueError('Unknown record kind')
        record = copy.deepcopy(change['record'])
        rid = record.get('id')
        if not rid:
            number = max([int(k[1:]) for k in records[kind]] or [0]) + 1
            rid = record['id'] = PREFIXES[kind] + str(number).zfill(3)
        if rid in explicit:
            raise ValueError('One change per record in a pass')
        explicit.add(rid)
        exists = rid in records[kind]
        operation = change.get('operation', 'add')
        if operation not in ('add', 'revise') or (operation == 'add' and exists) or (operation == 'revise' and not exists):
            raise ValueError('Add/revise does not match existing record: ' + rid)
        if operation == 'revise' and not change.get('reason'):
            raise ValueError('Corrections require a reason')
        if operation == 'revise':
            changed.add(rid)
        record['updated_revision'] = book['revision'] + 1
        records[kind][rid] = record
        changes.append({'kind': kind, 'operation': operation, 'reason': change.get('reason', ''), 'record': record})
    # Evidence/source corrections invalidate dependent findings until consciously reviewed.
    affected = set(changed)
    while True:
        expanded = affected | {rid for values in records.values() for rid, rec in values.items() if set(rec.get('refs', [])) & affected}
        if expanded == affected:
            break
        affected = expanded
    for rid in sorted(affected - explicit):
        if rid in records['evidence'] and records['evidence'][rid].get('verification', {}).get('status') == 'checked':
            rec = copy.deepcopy(records['evidence'][rid])
            rec.update(verification={'status': 'unverified'}, updated_revision=book['revision'] + 1)
            records['evidence'][rid] = rec
            changes.append({'kind': 'evidence', 'operation': 'revise', 'reason': 'Linked research changed; recheck this observation before reporting it.', 'record': rec})
        if rid in records['findings'] and records['findings'][rid].get('status') in ('supported', 'qualified'):
            rec = copy.deepcopy(records['findings'][rid])
            rec.update(status='needs_review', updated_revision=book['revision'] + 1)
            records['findings'][rid] = rec
            changes.append({'kind': 'findings', 'operation': 'revise', 'reason': 'Linked research changed; review this finding before reporting it.', 'record': rec})
    validate_records(records)
    result = copy.deepcopy(book)
    result['revision'] += 1
    result['events'].append({'revision': result['revision'], 'date': packet['date'], 'summary': packet['summary'], 'changes': changes})
    return result


def esc(value):
    return html.escape(str(value), quote=True)


CSS = '''
:root{color-scheme:light;--ink:#192f4b;--muted:#52616e;--line:#d6dde3;--paper:#f8f7f2}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:#202b33;font:16px/1.55 Arial,sans-serif}
main{max-width:1180px;margin:auto;padding:48px 40px}h1{font:48px/1.08 Georgia,serif;color:var(--ink);margin:12px 0 20px}h2{font:30px/1.2 Georgia,serif;color:var(--ink);margin:40px 0 16px}h3{font-size:19px;color:var(--ink)}p{margin:8px 0 16px}.eyebrow{font-size:12px;letter-spacing:.09em;text-transform:uppercase;color:var(--muted)}.meta,.refs{font-size:13px;color:var(--muted)}nav{display:flex;gap:18px;flex-wrap:wrap;border-block:1px solid var(--line);padding:14px 0;margin:24px 0}a{color:#244f79;overflow-wrap:anywhere}.card{background:white;border:1px solid var(--line);border-radius:8px;padding:22px 24px;margin:14px 0;break-inside:avoid}.tag{display:inline-block;border-radius:12px;background:#e5ebf2;padding:2px 10px;font-size:12px;margin-left:8px}.tag.needs_review,.tag.challenged{background:#f8d5cf}.tag.supported{background:#d3ebd5}.tag.qualified{background:#e2d6f2}.grid{display:grid;grid-template-columns:1fr 1fr;gap:24px}table{border-collapse:collapse;width:100%;background:white;font-size:14px}th,td{padding:14px 16px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top;overflow-wrap:anywhere}th{background:#e9edf1;color:var(--ink)}figure{margin:20px 0}figure img{max-width:100%;max-height:560px;object-fit:contain}figcaption{font-size:13px;color:var(--muted);margin-top:10px}.callout{border-left:4px solid #537b62;padding:16px 22px;background:#eaf1eb}.history{border-left:2px solid #c9d4df;padding-left:20px}.preserve{white-space:pre-wrap}footer{margin-top:40px;border-top:1px solid var(--line);padding-top:18px;font-size:12px;color:var(--muted)}@media(max-width:700px){main{padding:24px 18px}h1{font-size:34px}.grid{display:block}table{font-size:12px}th,td{padding:8px}}@media print{body{background:white}main{padding:0;max-width:none}nav{display:none}h2{break-after:avoid}a{color:inherit}figure img{max-height:400px}.card{box-shadow:none}thead{display:table-header-group}}
'''


def refs(record):
    return ' · '.join('<a href="#'+esc(r)+'">'+esc(r)+'</a>' for r in record.get('refs', [])) or 'None recorded'


def cards(records):
    output = []
    for rid, record in records.items():
        status = record.get('status', 'open')
        text = '<article class="card" id="'+esc(rid)+'"><div class="meta">'+esc(rid)+'<span class="tag '+esc(status)+'">'+esc(status.replace('_', ' '))+'</span></div><h3>'+esc(record.get('title', rid))+'</h3><p class="preserve">'+esc(record['text'])+'</p>'
        for key, label in [('origin','Origin'),('date','Date'),('scope','Scope'),('limit','Limit'),('next_test','Next test'),('owner','Owner'),('assistant','Assistant'),('menu','Menu choice')]:
            if record.get(key):
                text += '<p><strong>'+label+':</strong> '+esc(record[key])+'</p>'
        if rid.startswith(('S', 'E')):
            text += verification_note(record)
        if record.get('url'):
            text += '<p><a href="'+esc(record['url'])+'">'+esc(record['url'])+'</a></p>'
        if record.get('image_data'):
            text += '<figure><img src="'+esc(record['image_data'])+'" alt="'+esc(record.get('image_caption','Source image'))+'"><figcaption>'+esc(record['image_caption'])+'</figcaption></figure>'
        if record.get('raw_output'):
            text += '<details><summary>Original pass output</summary><p class="preserve">'+esc(record['raw_output'])+'</p></details>'
        text += '<div class="refs">Linked records: '+refs(record)+'</div></article>'
        output.append(text)
    return ''.join(output)


def verification_note(record):
    verification = record.get('verification', {})
    note = '<p><strong>Verification:</strong> '+esc(verification.get('status', 'unverified').replace('_', ' '))+'</p>'
    if verification.get('status') == 'checked':
        note += '<p><strong>Inspection:</strong> '+esc(verification['checked_by'])+' · '+esc(verification['checked_at'])+' · '+esc(verification['locator'])+'</p>'
        note += '<p><strong>Checked scope:</strong> '+esc(verification['scope'])+'</p>'
    return note


def evidence_table(records):
    rows = []
    for rid, record in records['evidence'].items():
        rows.append('<tr id="'+esc(rid)+'"><td>'+esc(rid)+'<br>'+refs(record)+verification_note(record)+'</td><td>'+esc(record['text'])+'</td><td>'+esc(record.get('scope','Not recorded'))+'</td><td>'+esc(record.get('limit','Not recorded'))+'</td></tr>')
    return '<table><thead><tr><th>Source</th><th>Observation</th><th>What it bears on</th><th>Limit</th></tr></thead><tbody>'+''.join(rows)+'</tbody></table>' if rows else '<p>No evidence recorded yet.</p>'


def report_records(book, report):
    records = materialize(book)
    selected = report['finding_ids']
    if not selected:
        raise ValueError('Choose at least one checked finding')
    for rid in selected:
        rec = records['findings'].get(rid)
        if not rec or rec.get('status') not in ('supported', 'qualified'):
            raise ValueError('Report selections must be supported or qualified findings: ' + rid)
    needed = set(selected)
    while True:
        more = needed | {ref for values in records.values() for rid, rec in values.items() if rid in needed for ref in rec.get('refs', [])}
        if more == needed:
            break
        needed = more
    result = {k: {rid: rec for rid, rec in values.items() if rid in needed} for k, values in records.items()}
    for kind in ('sources', 'evidence', 'findings'):
        for rid, rec in result[kind].items():
            if rec.get('status') in ('challenged', 'withdrawn', 'needs_review'):
                raise ValueError('Report depends on research requiring review: ' + rid)
            if kind in ('sources', 'evidence') and rec.get('verification', {}).get('status') != 'checked':
                raise ValueError('Report depends on unchecked source or evidence: ' + rid)
    return result


def report_snapshot(book, spec):
    return {'report': spec, 'workbook_id': book['workbook_id'], 'source_revision': book['revision'],
            'question': book['question'], 'records': report_records(book, spec),
            'source_sha256': hashlib.sha256(json.dumps(book, sort_keys=True).encode()).hexdigest()}


def document(book, report=None):
    records = materialize(book)
    if report:
        selected_records = report_records(book, report)
        findings = selected_records['findings']
        title, kind = report['title'], 'Research report · '+check_date(report['date'])
        body = '<section id="findings"><h2>Selected findings</h2>'+cards(findings)+'</section>'
        body += '<section id="evidence"><h2>Evidence behind the findings</h2>'+evidence_table(selected_records)+'</section>'
        body += '<section id="hypotheses"><h2>Interpretations and open tests</h2>'+cards(selected_records['hypotheses'])+'</section>'
        body += '<section id="passes"><h2>How the research developed</h2>'+cards(selected_records['passes'])+'</section>'
        body += '<section id="actions"><h2>Next research moves</h2>'+cards(selected_records['actions'])+'</section>'
        body += '<section id="sources"><h2>Sources and inspected images</h2>'+cards(selected_records['sources'])+'</section>'
        nav = ['findings','evidence','hypotheses','passes','sources']
        note = 'Dated snapshot from workbook revision '+str(book['revision'])+'. Later research does not rewrite this edition. Audience: '+report.get('audience','Not specified')+'.'
    else:
        title, kind = book['title'], 'Living research workbook'
        nav = ['findings','hypotheses','evidence','passes','actions','sources','history']
        labels = {'findings':'What we understand now','hypotheses':'Competing explanations','evidence':'Evidence register','passes':'StoryEngine and research passes','actions':'Open questions and next moves','sources':'Sources and inspected images'}
        body = ''.join('<section id="'+k+'"><h2>'+labels[k]+'</h2>'+(evidence_table(records) if k == 'evidence' else cards(records[k]) or '<p>Nothing recorded yet.</p>')+'</section>' for k in nav[:-1])
        body += '<section id="history"><h2>How understanding changed</h2><div class="history">'
        for event in reversed(book['events']):
            body += '<article><h3>Revision '+str(event['revision'])+' · '+esc(event['date'])+'</h3><p>'+esc(event['summary'])+'</p><ul>'
            for change in event['changes']:
                body += '<li>'+esc(change['record']['id'])+' · '+esc(change['operation'])+': '+esc(change.get('reason') or change['record'].get('title','Research added'))+'</li>'
            body += '</ul></article>'
        body += '</div></section>'
        note = 'To continue later, upload the workbook ZIP or research.json and ask to add research. The HTML is a readable view; the research record retains the full history.'
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+esc(title)+'</title><style>'+CSS+'</style></head><body><main><div class="eyebrow">StoryEngine research · '+esc(kind)+'</div><h1>'+esc(title)+'</h1><p><strong>Working question:</strong> '+esc(book['question'])+'</p><div class="meta">Workbook '+esc(book['workbook_id'])+' · Revision '+str(book['revision'])+'</div><nav>'+''.join('<a href="#'+k+'">'+k.title()+'</a>' for k in nav)+'</nav><p class="callout">'+esc(note)+'</p>'+body+'<footer>Structure and hypotheses retain their recorded origins. Source evidence, host interpretation and researcher decisions remain distinct. This file does not establish that a gateway pass ran.</footer></main></body></html>'


def export_bundle(book, path):
    materialize(book)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, 'x', zipfile.ZIP_DEFLATED) as z:
        z.writestr('research.json', json.dumps(book, ensure_ascii=False, indent=2))
        z.writestr('workbook.html', document(book))
        z.writestr('CONTINUE.txt', 'Open workbook.html to read. To add research, upload this ZIP or research.json to your assistant and ask it to continue with StoryEngine Integration. Keep the new revision it returns. There is no automatic cloud synchronization. Older reports remain dated snapshots.\n')


def load_bundle(path):
    with zipfile.ZipFile(path) as z:
        info = z.getinfo('research.json')
        if info.file_size > 50_000_000:
            raise ValueError('Workbook exceeds 50 MB')
        book = json.loads(z.read(info))
    materialize(book)
    return book


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['init','add','check','html','bundle','resume','report'])
    parser.add_argument('--book', required=True)
    parser.add_argument('--out')
    parser.add_argument('--packet')
    parser.add_argument('--title')
    parser.add_argument('--question')
    parser.add_argument('--date')
    args = parser.parse_args()
    if args.command == 'init':
        if not all([args.title,args.question,args.date]):
            parser.error('init needs --title --question --date')
        write(args.book, create(args.title,args.question,args.date), exclusive=True)
        return
    book = load_bundle(args.book) if args.command == 'resume' else read(args.book)
    materialize(book)
    if args.command == 'check':
        print(json.dumps({'valid':True,'revision':book['revision'],'records':{k:len(v) for k,v in materialize(book).items()}}))
        return
    if not args.out:
        parser.error('This command needs --out; save a new revision rather than overwriting')
    if args.command == 'add':
        write(args.out, apply(book,read(args.packet)), exclusive=True)
    elif args.command == 'resume':
        write(args.out,book,exclusive=True)
    elif args.command == 'bundle':
        export_bundle(book,args.out)
    elif args.command == 'html':
        with Path(args.out).open('x',encoding='utf-8') as f:
            f.write(document(book))
    elif args.command == 'report':
        spec = read(args.packet)
        output = document(book,spec)
        target = Path(args.out)
        snapshot = target.with_suffix('.snapshot.json')
        if target.exists() or snapshot.exists():
            raise ValueError('Report edition exists; choose a new edition filename')
        # Save selected research only; keep unrelated workbook material private.
        write(snapshot, report_snapshot(book, spec), exclusive=True)
        with target.open('x',encoding='utf-8') as f:
            f.write(output)
    print(json.dumps({'saved':args.out,'source_revision':book['revision']}))


if __name__ == '__main__':
    main()
