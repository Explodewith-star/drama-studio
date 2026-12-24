"""Documentation regression tests. No GPU, network or approval decisions."""
import csv
import json
import re
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
PLAN = json.loads((ROOT / 'manifests/plan.json').read_text(encoding='utf8'))
TASKS = PLAN['tasks']
STAGES = 'S0 S1 S1A S1B S2 S2B S2C S2A S3 S3A S4 S4A S5'.split()


def read(rel):
    return (ROOT / rel).read_text(encoding='utf-8-sig')


def check_order(tasks):
    seen = set()
    for task in tasks:
        if task['id'] in seen or not set(task['requires']).issubset(seen):
            raise ValueError(task['id'])
        seen.add(task['id'])


class PlanChecks(unittest.TestCase):
    def test_task_graph(self):
        check_order(TASKS)
        self.assertEqual(list(dict.fromkeys(t['stage'] for t in TASKS)), STAGES)
        deps = {t['id']: set(t['requires']) for t in TASKS}
        for name, expected in {'B02': ['B01'], 'T01': ['M02', 'A04', 'A05'],
                               'P01': ['T03'], 'E01': ['W02'], 'F01': ['R02']}.items():
            self.assertEqual(deps[name], set(expected))

    def test_invalid_dependencies(self):
        for bad in (TASKS+[TASKS[0]], [dict(TASKS[0], requires=['A01'])]+TASKS[1:],
                    TASKS+[dict(TASKS[0], id='ZZ', requires=['unknown'])]):
            self.assertRaises(ValueError, check_order, bad)

    def test_queue_matches(self):
        rows = [list(map(str.strip, line.strip('|').split('|')))
                for line in read('plan/06-Handoff/QUEUE.md').splitlines() if line.startswith('|')]
        self.assertEqual(rows[2:], [[t['id'], t['stage'], '、'.join(t['requires']) or '无',
                         t['result'], '、'.join(t['cases'])] for t in TASKS])

    def test_cases_once(self):
        rows = list(csv.reader(read('plan/05-QA/cases.csv').splitlines()))
        ids = [row[0] for row in rows[1:]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertCountEqual(ids, [k for task in TASKS for k in task['cases']])
        for row in rows[1:]:
            self.assertEqual(len(row), len(rows[0]))
            self.assertTrue(all(row[:5]))
            self.assertEqual(row[8], 'NOT RUN')
            self.assertEqual(row[1], row[0].split('-')[0])
        for t in TASKS:
            self.assertTrue(all(k.startswith(t['stage']+'-') for k in t['cases']))

    def test_navigation(self):
        self.assertEqual(PLAN['sequence'], STAGES)
        for doc in ['ROADMAP.md', 'plan/START.md', 'plan/01-Plan/PLAN.md']:
            self.assertEqual(re.findall(r'02-Runbooks/(S\d[A-Z]?)\.md', read(doc)), STAGES)
        for stage in STAGES:
            self.assertTrue(read('stages/'+stage+'/README.md'))
            run = read('plan/02-Runbooks/'+stage+'.md')
            if stage in ('S1B','S2B','S2C','S3A','S4A'):
                self.assertTrue(read('plan/03-Engineering/'+stage+'.md'))
                for task in TASKS:
                    if task['stage']==stage:
                        for code in [task['id'],*task['cases']]:
                            self.assertIn(code, run)

    def test_images_and_contract(self):
        prefix = ROOT/'plan/01-Plan'
        self.assertTrue(ElementTree.parse(prefix/'architecture.svg').getroot().tag.endswith('svg'))
        self.assertEqual((prefix/'architecture.png').read_bytes()[:8], b'\x89PNG\r\n\x1a\n')
        self.assertIn('flowchart TD', read('plan/01-Plan/architecture.mmd'))
        sample = read('plan/04-Contracts/V12.md').split('```json')[1].split('```')[0]
        self.assertEqual(json.loads(sample)['schema_version'], PLAN['version'])
        status = json.loads(read('manifests/status.json'))
        self.assertEqual(status['plan_version'], PLAN['version'])
        self.assertIn(status['task'], {t['id'] for t in TASKS})
