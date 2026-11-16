#!/usr/bin/env python3
"""skill_usage_scan.py - the wider usage sweep behind the 2026-11-16 audit.

skill_usage_report.py counts Skill-tool calls in top-level sessions only. This one also reads
subagent transcripts and counts, per lab skill: Skill-tool calls, sessions that READ or EDITED a
skill file, sessions whose Agent prompts name the skill, user slash commands, and how often the
deletion tripwire and the fan-out guard blocked. A skill can show zero loads and still be read in
several sessions; only this sweep sees that.

Run from anywhere: python tools/skill_usage_scan.py   (reads ~/.claude/projects, prints a table)
Limits: one machine, and only as far back as Claude Code keeps transcripts (about 40 days).
"""
import json,re,glob,os,collections,sys
from pathlib import Path
P=Path.home()/'.claude'/'projects'
LAB=sorted(p.parent.name for p in (Path(__file__).resolve().parent.parent/'skills').glob('*/SKILL.md'))
pat=re.compile(r'skills[\/]+('+'|'.join(map(re.escape,LAB))+r')[\/]')
cmdpat=re.compile(r'<command-name>/?([\w:\-]+)</command-name>')
D=lambda:collections.defaultdict(set)
skill_main,skill_sub,reads,edits,agentm,slash,textm=D(),D(),D(),D(),D(),D(),D()
skill_calls=collections.Counter(); months=collections.defaultdict(collections.Counter)
trip_blocks=set(); trip_n=0; trip_ok=0; fan=0; fan_s=set()
sessions={}; models=collections.Counter(); allskills=collections.Counter()
sub_tokens=collections.Counter()
for f in P.glob('**/*.jsonl'):
    rel=f.relative_to(P); proj=rel.parts[0]; sub='subagents' in rel.parts
    sid=rel.parts[1].replace('.jsonl','')
    key=(proj,sid)
    with open(f,encoding='utf-8',errors='replace') as fh:
        for line in fh:
            if '"type":"assistant"' not in line and '"type":"user"' not in line: continue
            try: d=json.loads(line)
            except: continue
            t=d.get('type'); ts=(d.get('timestamp') or '')[:10]
            m=d.get('message') or {}; c=m.get('content')
            if key not in sessions and ts and not sub: sessions[key]=ts
            if t=='assistant':
                if not sub and m.get('model'): models[(key,m['model'])]+=1
                if not isinstance(c,list): continue
                for b in c:
                    if not isinstance(b,dict): continue
                    if b.get('type')=='text':
                        tx=b.get('text','')
                        for s in LAB:
                            if s in tx: textm[s].add(key)
                    if b.get('type')!='tool_use': continue
                    n=b.get('name'); i=b.get('input') or {}
                    if n=='Skill':
                        s=(i.get('skill') or '')
                        allskills[s]+=1
                        s2=s.split(':')[-1]
                        if s2 in LAB:
                            (skill_sub if sub else skill_main)[s2].add(key); skill_calls[s2]+=1; months[s2][ts[:7]]+=1
                    elif n in('Read','Edit','Write','NotebookEdit'):
                        mm=pat.search(i.get('file_path','') or '')
                        if mm: (reads if n=='Read' else edits)[mm.group(1)].add(key)
                    elif n in('Agent','Task'):
                        pr=(i.get('prompt') or '')+(i.get('description') or '')
                        for s in LAB:
                            if s in pr or (s=='nemesis-review' and re.search('nemesis',pr,re.I)) or (s=='paladin-review' and re.search('paladin',pr,re.I)): agentm[s].add(key)
                    elif n in('Bash','PowerShell'):
                        cm=i.get('command','') or ''
                        if 'tripwire-approved:' in cm: trip_ok+=1
                        for mm in pat.finditer(cm): reads[mm.group(1)].add(key)
            else:
                if isinstance(c,str):
                    for mm in cmdpat.finditer(c):
                        s=mm.group(1).split(':')[-1]
                        if s in LAB: slash[s].add(key)
                elif isinstance(c,list):
                    for b in c:
                        if not isinstance(b,dict): continue
                        if b.get('type')=='text':
                            for mm in cmdpat.finditer(b.get('text','')):
                                s=mm.group(1).split(':')[-1]
                                if s in LAB: slash[s].add(key)
                        if b.get('type')=='tool_result':
                            tx=json.dumps(b.get('content'))
                            if 'TRIPWIRE: destructive command blocked' in tx: trip_n+=1; trip_blocks.add(key)
                            if 'guard_fanout' in tx or 'FANOUT' in tx: fan+=1; fan_s.add(key)
print('top-level sessions',len(sessions), min(sessions.values()), max(sessions.values()))
pc=collections.Counter(k[0][-28:] for k in sessions); print(pc.most_common())
ms=collections.Counter()
for (k,mo),n in models.items(): ms[mo]+=1
print('sessions by model (a session can count twice):',ms.most_common())
print('\nSKILL | SkillTool calls | main sess | sub sess | slash sess | Read sess | Edit sess | Agent-prompt sess | text-mention sess | months')
for s in LAB:
    print(f"{s:34} {skill_calls[s]:3} {len(skill_main[s]):3} {len(skill_sub[s]):3} {len(slash[s]):3} {len(reads[s]):3} {len(edits[s]):3} {len(agentm[s]):3} {len(textm[s]):3}  {dict(months[s])}")
print('\ntripwire blocks',trip_n,'in sessions',len(trip_blocks),'approved reruns',trip_ok,'| fanout guard hits',fan,len(fan_s))
print('\nall skills by Skill tool:'); 
for s,n in allskills.most_common(): print('  ',n,s)
