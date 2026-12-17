import copy
import json
import unittest
from pathlib import Path
from engine import analyze, md

BASE=json.loads(Path(__file__).with_name('example.json').read_text(encoding='utf-8'))

class TestFPCM(unittest.TestCase):
    def fresh(self):
        return copy.deepcopy(BASE)

    def adequate(self, o, risk='low'):
        o['feasibility']='possible'
        o['risk']=risk
        o['coverage']={k:'met' for k in o['coverage']}

    def test_partial_solution_escalates_after_exhaustion(self):
        r=analyze(self.fresh())
        self.assertEqual(r['summary']['dilemmas'],1)
        self.assertEqual(r['path']['status'],'incomplete')

    def test_adequate_direct_solution_blocks_alternatives(self):
        d=self.fresh(); self.adequate(d['problems'][0]['solutions'][0]); r=analyze(d)
        self.assertEqual(r['summary']['dilemmas'],0)
        self.assertIsNone(r['problems'][0]['dilemma'])
        self.assertEqual(r['path']['status'],'complete_candidate')

    def test_no_exhaustion_keeps_pending(self):
        d=self.fresh(); d['problems'][0]['direct_search_exhausted']=False
        self.assertEqual(analyze(d)['problems'][0]['route'],'pending')

    def test_unknown_direct_is_not_impossible(self):
        d=self.fresh(); o=d['problems'][0]['solutions'][0]; o['coverage']={k:'unknown' for k in o['coverage']}
        self.assertEqual(analyze(d)['problems'][0]['route'],'pending')

    def test_risk_preference_in_alternatives(self):
        d=self.fresh(); a=d['problems'][0]['dilemma']['alternatives']; self.adequate(a[0],'high'); self.adequate(a[1],'low')
        r=analyze(d); self.assertEqual(r['path']['steps'][0]['option']['id'],'A-02'); self.assertEqual(r['path']['status'],'complete_candidate')

    def test_tied_risks_not_arbitrarily_selected(self):
        d=self.fresh(); a=d['problems'][0]['dilemma']['alternatives']; self.adequate(a[0]); self.adequate(a[1]); r=analyze(d)
        self.assertEqual(r['path']['status'],'incomplete'); self.assertEqual(r['problems'][0]['selection_reason'],'equal_risk_options')

    def test_unknown_risk_stops_selection(self):
        d=self.fresh(); a=d['problems'][0]['dilemma']['alternatives']; self.adequate(a[0]); self.adequate(a[1],'unknown')
        self.assertEqual(analyze(d)['path']['status'],'incomplete')

    def test_missing_coverage_rejected(self):
        d=self.fresh(); d['problems'][0]['solutions'][0]['coverage']={}
        with self.assertRaises(ValueError): analyze(d)

    def test_missing_exhaustion_evidence_rejected(self):
        d=self.fresh(); d['problems'][0]['exhaustion_evidence']=''
        with self.assertRaises(ValueError): analyze(d)

    def test_problem_priority_order(self):
        d=self.fresh(); p=copy.deepcopy(d['problems'][0]); p['id']='P-02'; p['priority']='high'; d['problems'].append(p)
        self.assertEqual(analyze(d)['problems'][0]['id'],'P-02')

    def test_dilemma_priority_independent(self):
        d=self.fresh(); d['problems'][0]['priority']='high'; d['problems'][0]['dilemma']['priority']='low'; p=copy.deepcopy(d['problems'][0]); p['id']='P-02'; p['priority']='low'; p['dilemma']['priority']='high'; d['problems'].append(p)
        r=analyze(d); self.assertEqual(r['problems'][0]['id'],'P-01'); self.assertEqual(r['dilemma_order'],['P-02','P-01'])

    def test_options_possible_before_impossible_and_unknown(self):
        d=self.fresh(); a=d['problems'][0]['dilemma']['alternatives']; a[0]['feasibility']='impossible'; a[1]['feasibility']='possible'; r=analyze(d)
        self.assertEqual([x['id'] for x in r['problems'][0]['dilemma']['alternatives']],['A-02','A-01'])

    def test_report_separate_tables(self):
        t=md(analyze(self.fresh())); self.assertIn('## 2. الحلول',t); self.assertIn('## 4. البدائل',t); self.assertIn('غير مكتمل',t)

    def test_empty_is_not_complete(self):
        self.assertEqual(analyze({'scope':'test','problems':[]})['path']['status'],'incomplete')

if __name__=='__main__': unittest.main()
