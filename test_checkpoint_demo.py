import pathlib, tempfile, json, unittest
from checkpoint_demo import next_demo_slice


class CheckpointDemoTests(unittest.TestCase):
    def test_completed_current_feature_does_not_hide_unfinished_feature(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d)
            # Feature 'old' is done, 'next' is planned with two acceptance items
            (p / 'feature-plan.json').write_text(
                json.dumps({
                    'current_feature': 'old',
                    'features': [
                        {'id': 'old', 'status': 'done', 'acceptance': ['done']},
                        {'id': 'next', 'title': 'Next', 'status': 'planned', 'acceptance': ['first', 'second']}
                    ]
                })
            )
            selected = next_demo_slice(p)
            # Should select the 'next' feature (first unfinished)
            self.assertEqual(selected['id'], 'next')
            self.assertEqual(selected['acceptance_item'], 'first')

    def test_malformed_plan_is_not_a_gate(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d)
            # Empty list
            (p / 'feature-plan.json').write_text('[]')
            self.assertIsNone(next_demo_slice(p))
            # Malformed JSON
            (p / 'feature-plan.json').write_text('not json')
            self.assertIsNone(next_demo_slice(p))
            # Missing features key
            (p / 'feature-plan.json').write_text(json.dumps({'other': 'value'}))
            self.assertIsNone(next_demo_slice(p))

    def test_in_progress_current_feature_is_selected(self):
        """Verify that when current_feature matches an in_progress feature,
        that feature is selected (not skipped over)."""
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d)
            (p / 'feature-plan.json').write_text(json.dumps({
                'current_feature': 'middle',
                'features': [
                    {'id': 'first', 'status': 'done', 'acceptance': ['done']},
                    {'id': 'middle', 'status': 'in_progress', 'acceptance': ['step1', 'step2']},
                    {'id': 'last', 'status': 'planned', 'acceptance': ['first', 'second']}
                ]
            }))
            selected = next_demo_slice(p)
            # Should select the 'middle' feature (current_feature match)
            self.assertEqual(selected['id'], 'middle')
            self.assertEqual(selected['acceptance_item'], 'step1')
