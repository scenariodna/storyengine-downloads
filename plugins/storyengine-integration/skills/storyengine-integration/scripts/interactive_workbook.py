#!/usr/bin/env python3
"""Create, render and package portable StoryEngine workbooks. Standard library only."""
import argparse
import json
from pathlib import Path
import zipfile
import research_workbook as rw

ROOT=Path(__file__).resolve().parent.parent

def read_book(path):
    p=Path(path)
    b=rw.load_bundle(p) if p.suffix.lower()=='.zip' else rw.read(p)
    rw.materialize(b)
    return b

def render(book,mode):
    rw.materialize(book)
    existing=book.get('workbook_context',{}).get('mode')
    if existing and existing!=mode:
        raise ValueError('Workbook belongs to '+existing+'; preserve its original context or explicitly reconcile in chat.')
    template=(ROOT/'assets/living-workbook.html').read_text()
    # Replace the context first so arbitrary research text cannot act as a template token.
    return template.replace('__WORKBOOK_CONTEXT__',json.dumps({'mode':mode})).replace('__RESEARCH_RECORD__',json.dumps(book,ensure_ascii=False).replace('<','\\u003c'))

def continuation(mode):
    label='StoryEngine Workshop' if mode=='workshop' else 'StoryEngine Integration'
    return ('Continue this investigation with '+label+'. Upload this ZIP or research.json. Preserve its identity, full history, evidence status and researcher reflections.\n'
      'Use the chat for analysis; keep the summary, appropriate inline maps, evidence and next-step options visible.\n'
      'In an interactive view use Save through your chat: copy the complete record, paste it into your private chat, request a downloadable JSON file, and keep that file.\n'
      'Direct downloads may be blocked in an artifact. A click is not proof of saving. Files, chats and views do not synchronize.\n'
      'Open saved record reloads the latest file into this viewer. Retain earlier reports unchanged. In Workshop preserve the learner’s module, reflection and learning menu.\n')

def bundle(book,mode,out,prior=None):
    html=render(book,mode)
    with zipfile.ZipFile(out,'x',zipfile.ZIP_DEFLATED) as z:
        if prior:
            old=read_book(prior)
            if old['workbook_id']!=book['workbook_id'] or book['events'][:old['revision']]!=old['events']:
                raise ValueError('Prior bundle is not an ancestor of this record')
            with zipfile.ZipFile(prior) as previous:
                for info in previous.infolist():
                    if info.filename in ('research.json','workbook.html','CONTINUE.txt') or info.is_dir():continue
                    if info.file_size>50_000_000:raise ValueError('Prior attachment exceeds 50 MB')
                    if info.filename.startswith('/') or '..' in Path(info.filename).parts:raise ValueError('Unsafe archive path')
                    z.writestr(info,previous.read(info))
        z.writestr('research.json',json.dumps(book,ensure_ascii=False,indent=2))
        z.writestr('workbook.html',html)
        z.writestr('CONTINUE.txt',continuation(mode))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['init','html','bundle'])
    p.add_argument('--book',required=True);p.add_argument('--mode',required=True,choices=['integration','workshop'])
    p.add_argument('--out');p.add_argument('--title');p.add_argument('--question');p.add_argument('--date');p.add_argument('--module');p.add_argument('--prior')
    a=p.parse_args()
    if a.command=='init':
        if not all([a.title,a.question,a.date]):p.error('init requires title, question and date')
        b=rw.create(a.title,a.question,a.date);b['workbook_context']={'mode':a.mode}
        if a.module:b['workbook_context']['module']=a.module
        rw.write(a.book,b,exclusive=True);return
    if not a.out:p.error('Use a new --out path')
    b=read_book(a.book)
    if a.command=='html':
        with Path(a.out).open('x',encoding='utf-8') as f:f.write(render(b,a.mode))
    else:bundle(b,a.mode,a.out,a.prior)
if __name__=='__main__':main()
