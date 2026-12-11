"""Demonstration of bounded checkpoint pattern from checkpoint_scope module.

Chooses a small unfinished acceptance item rather than rechecking completed work.
"""
import json
from pathlib import Path
import sys

# Add /opt/alan-portfolio to path for bounded_reports import
sys.path.insert(0, '/opt/alan-portfolio')
from bounded_reports import read_json


def next_demo_slice(repo):
    """Select the smallest useful part of an unfinished acceptance item.

    Follows the same pattern as checkpoint_scope.next_slice but for
    demonstration purposes. Implements only one acceptance item per feature.
    """
    try:
        plan = read_json(repo / 'feature-plan.json')
    except (OSError, ValueError):
        return None
    if not isinstance(plan, dict) or not isinstance(plan.get('features'), list):
        return None
    pending = [f for f in plan['features']
               if isinstance(f, dict) and f.get('status') in {'planned', 'in_progress'}]
    if not pending:
        return None
    # Pick the first unfinished feature (current or next)
    feature = next((f for f in pending if f.get('id') == plan.get('current_feature')), pending[0])
    acceptance = feature.get('acceptance')
    if not isinstance(acceptance, list) or not acceptance:
        return None
    # Return only the first acceptance item - the smallest useful part
    return {
        'id': feature.get('id'),
        'title': feature.get('title'),
        'acceptance_item': acceptance[0],
        'instruction': ('Implement only the smallest useful part of this '
                        'acceptance item, with a targeted test. If the item is '
                        'large, implement one supporting function or endpoint '
                        'and keep the feature in_progress. Do not simply '
                        're-verify a previously completed feature. Do not '
                        'claim remaining acceptance items are finished.')
    }
