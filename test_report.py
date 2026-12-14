import io
import json
import sys
import unittest
from unittest.mock import patch, Mock
from report import report, run


class TikTokTest(unittest.TestCase):
    def test_demo(self):
        with patch.object(sys, 'argv', ['report.py']), patch('sys.stdout', new_callable=io.StringIO) as out:
            run()
            rows = json.loads(out.getvalue())['report']
            self.assertEqual([r['like_rate_pct'] for r in rows], [7.5, 2, None])

    def test_unknown_and_zero(self):
        rows = report([{}, {'metrics': {'views': '22', 'likes': 0}}, {'metrics': {'views': -1, 'likes': 1}}])
        self.assertEqual([r['like_rate_pct'] for r in rows], [0, None, None])

    def test_empty(self):
        self.assertEqual(report([]), [])

    def test_single_page(self):
        sdk = Mock()
        call = sdk.OneFeedAPI.return_value.call
        call.return_value = {'data': {'items': []}, 'page': {'has_more': True}}
        with patch.dict(sys.modules, onefeedapi=sdk), patch.object(sys, 'argv', [
                'report.py', '--live', 'coffee', '--max-price', '0.02']), patch('sys.stdout', new_callable=io.StringIO):
            run()
        call.assert_called_once()
        self.assertEqual(call.call_args.args, ('tiktok.videos.search', {
            'query': 'coffee', 'published_within': 'week', 'sort': 'latest'}))
        self.assertEqual(call.call_args.kwargs['max_price'], '0.02')
