import unittest,tempfile
from pathlib import Path
from model import voltage_drop,analyze,validate_wires

class PanelTests(unittest.TestCase):
    def test_known_loop_drop(self):
        self.assertAlmostEqual(voltage_drop(2,10,1.5),.4666666667)
    def test_zero_length(self): self.assertEqual(voltage_drop(2,0,1),0)
    def test_invalid_area(self):
        for area in (0,-1,float('nan')):
            with self.assertRaises(ValueError): voltage_drop(1,10,area)
    def test_budget_matches_schedule(self):
        r=analyze('data/loads.csv')
        self.assertAlmostEqual(r['total_current_A'],7.4); self.assertTrue(r['psu_budget_pass'])
        self.assertTrue(r['voltage_drop_pass']); self.assertEqual(r['sccr'],'UNDETERMINED')
    def test_undersized_psu_fails(self): self.assertFalse(analyze('data/loads.csv',psu_A=5)['psu_budget_pass'])
    def test_wire_schedule(self): self.assertEqual(validate_wires('data/wires.csv'),12)
    def test_duplicate_wires_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'w.csv'; p.write_text('wire_id,from,to,area_mm2,one_way_m\n1,A,B,1,2\n1,B,C,1,2\n')
            with self.assertRaises(ValueError): validate_wires(p)
    def test_long_run_fails_drop_target(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'l.csv'; p.write_text('tag,voltage_V,current_A,one_way_m,area_mm2\nA,24,2,100,0.75\n')
            self.assertFalse(analyze(p)['voltage_drop_pass'])

if __name__=='__main__': unittest.main()
