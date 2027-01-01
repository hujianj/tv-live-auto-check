"""Offline tests: candidate export must not depend on media availability."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import MagicMock, patch

import build
from source_adapters import Channel
from source_config import SourceSpec


class UnverifiedTests(unittest.TestCase):
    def setUp(self):
        self.spec = SourceSpec('zbds_iptv4_txt', 'https://catalog.test/list', True,
                               rights_status='approved')

    def test_unreachable_and_not247_retained_without_media_requests(self):
        document = '央视频道,#genre#\nCCTV-1 [Not 24/7],https://unreachable.test/offline.m3u8\n'
        with tempfile.TemporaryDirectory() as folder, patch.object(
                build, 'fetch_url', return_value=(200, 'text/plain', document.encode(), self.spec.url, False)) as fetch, patch(
                'verify_sources.probe_media', side_effect=AssertionError('media probe called')), patch(
                'verify_sources.decode_video', side_effect=AssertionError('decoder called')):
            report = build.build(Path(folder), [self.spec])
            self.assertEqual(report['addresses'], 1)
            self.assertEqual(report['media_requests'], 0)
            self.assertFalse(report['playback_verified'])
            self.assertEqual(fetch.call_count, 1)
            self.assertEqual(fetch.call_args.args, (self.spec.url,))
            self.assertIn('CCTV-1,https://unreachable.test/offline.m3u8', (Path(folder) / build.TXT).read_text(encoding='utf-8'))

    def test_all_backups_dedup_sort_and_existing_groups(self):
        channels = [Channel('CCTV-10', 'https://tv.test/10'), Channel('CCTV-2', 'https://tv.test/2'),
                    Channel('吉林卫视', 'https://tv.test/jl'), Channel('国产动漫', 'https://tv.test/kids'),
                    Channel('翡翠台', 'https://tv.test/hk', country='hk', language='yue')]
        channels += [Channel('CCTV1高清', f'https://tv.test/1/{i}') for i in range(15)]
        channels += [Channel('CCTV-1', 'https://tv.test/1/0')]
        rows = build.ordered_rows([build.normalize(channel, self.spec)[0] for channel in channels])
        self.assertEqual(len([r for r in rows if r['name'] == 'CCTV-1']), 15)
        self.assertEqual([r['name'] for r in rows][15:17], ['CCTV-2', 'CCTV-10'])
        self.assertEqual(list(dict.fromkeys(r['group'] for r in rows)), ['央视频道', '卫视频道', '少儿动漫', '港澳台频道'])
        payloads = build.render(rows)
        lines = payloads[build.MULTI].decode().splitlines()
        self.assertEqual(lines[:4], [
            '央视频道,#genre#', 'CCTV-1,' + '#'.join(r['url'] for r in rows[:15]),
            'CCTV-2,https://tv.test/2', 'CCTV-10,https://tv.test/10'])
        self.assertEqual([line for line in lines if line.endswith(',#genre#')],
                         ['央视频道,#genre#', '卫视频道,#genre#', '少儿动漫,#genre#', '港澳台频道,#genre#'])
        self.assertEqual(len(lines), 4 + 6)
        self.assertEqual(len(payloads[build.TXT].decode().splitlines()), 4 + 20)

    def test_multiline_preserves_escaped_hash_and_rejects_malformed_routes(self):
        first, second = 'http://tv.test/a%23b', 'https://tv.test/c'
        channels = [Channel('CCTV-1', url) for url in (first, second)]
        payloads = build.render([build.normalize(channel, self.spec)[0] for channel in channels])
        prefix = '央视频道,#genre#\nCCTV-1,'
        self.assertEqual(payloads[build.MULTI], (prefix + first + '#' + second + '\n').encode())
        for routes in (first, second + '#' + first, first + '##' + second,
                       first + '#' + second + '#', first + '#' + first + '#' + second,
                       first + '\nCCTV-1,' + second):
            with self.subTest(routes=routes), self.assertRaises(ValueError):
                build.validate_documents({**payloads, build.MULTI: (prefix + routes + '\n').encode()})

    def test_legacy_snapshot_upgrades_and_derived_file_self_repairs(self):
        channels = [Channel('吉林卫视', 'https://tv.test/a'), Channel('吉林卫视', 'https://tv.test/b')]
        def fetcher(spec):
            return channels, {'state': 'fetched', 'parsed': 2}
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            report = build.build(root, [self.spec], fetcher)
            original = {name: (root / name).read_bytes() for name in build.PLAYLISTS}
            del report['files'][build.MULTI], report['multi_address_channels'], report['max_addresses_per_channel']
            (root / build.REPORT).write_text(json.dumps(report), encoding='utf-8')
            (root / build.MULTI).unlink()
            updated = build.build(root, [self.spec], fetcher)
            self.assertEqual(updated['multi_address_channels'], 1)
            self.assertEqual(updated['max_addresses_per_channel'], 2)
            self.assertEqual(set(updated['files']), set(build.PLAYLISTS))
            self.assertEqual(original, {name: (root / name).read_bytes() for name in build.PLAYLISTS})
            (root / build.MULTI).write_bytes(b'damaged')
            build.build(root, [self.spec], fetcher)
            self.assertEqual((root / build.MULTI).read_bytes(), original[build.MULTI])

    def test_fixed_endpoint_detects_stale_multiline_only(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            build.build(root, [self.spec], lambda s: ([Channel('CCTV-1', 'https://tv.test/1')],
                                                      {'state': 'fetched', 'parsed': 1}))
            def response(request, timeout):
                name = request.full_url.rsplit('/', 1)[1]
                reply = MagicMock(status=200, headers={})
                reply.__enter__.return_value = reply
                reply.geturl.return_value = request.full_url
                reply.read.return_value = b'stale' if name == build.MULTI else (root / name).read_bytes()
                return reply
            with patch.object(build, 'public_urlopen', side_effect=response), patch.object(
                    build.time, 'sleep'), self.assertRaisesRegex(ValueError, 'endpoint not current'):
                build.check_endpoint(root, 'owner/repo', 'main')
            report = json.loads((root / 'output/unverified/endpoint-report.json').read_bytes())
            self.assertEqual([r['current'] for r in report], [True, True, False])
            self.assertTrue(report[-1]['url'].endswith('/' + build.MULTI))

    def test_chinese_scope_and_sensitive_urls_still_filtered(self):
        rejected = [Channel('BBC', 'https://tv.test/bbc'), Channel('明珠台', 'https://tv.test/pearl'),
                    Channel('中文新闻', 'https://tv.test/news', country='us'),
                    Channel('中文新闻', 'https://tv.test/news', language='eng'),
                    Channel('CCTV-1', 'https://tv.test/live?token=secret'),
                    Channel('CCTV-1', 'http://192.168.1.1/live'),
                    Channel('group-title=污染', 'https://tv.test/live')]
        for channel in rejected:
            with self.subTest(channel=channel):
                self.assertIsNone(build.normalize(channel, self.spec)[0])
        pending = SourceSpec('pending', 'https://catalog.test/pending', True)
        self.assertIsNone(build.normalize(Channel('CCTV-1', 'https://tv.test/1'), pending)[0])

    def test_partial_failure_preserves_prior_source_snapshot(self):
        other = SourceSpec('backup', 'https://catalog.test/backup', True, rights_status='approved')
        def initial(spec):
            name = 'CCTV-1' if spec == self.spec else '吉林卫视'
            return [Channel(name, f'https://tv.test/{spec.name}')], {'state': 'fetched', 'parsed': 1}
        def later(spec):
            if spec == self.spec:
                return [], {'state': 'fetch_failed', 'parsed': 0, 'error': 'timeout'}
            return initial(spec)
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            build.build(root, [self.spec, other], initial)
            before = (root / build.TXT).read_bytes()
            report = build.build(root, [self.spec, other], later)
            self.assertEqual(before, (root / build.TXT).read_bytes())
            self.assertEqual(report['sources'][self.spec.name]['retained_previous_rows'], 1)
            self.assertFalse(report['playback_verified'])

    def test_known_webpages_rejected_but_dynamic_streams_retained(self):
        for url in ('https://www.youtube.com/watch?v=abc',
                    'https://m.youtube.com/@channel/live',
                    'https://youtu.be/abc', 'https://www.youtube-nocookie.com/embed/abc'):
            with self.subTest(url=url):
                self.assertEqual(build.normalize(Channel('中文新闻', url), self.spec),
                                 (None, 'webpage_not_direct_stream'))
        self.assertIsNotNone(build.normalize(
            Channel('CCTV-1', 'https://tv.test/live.php?id=1'), self.spec)[0])

    def test_mislabeled_cgtn_english_stream_rejected(self):
        channel = Channel('CCTV-4中文国际（美）',
                          'https://global.cgtn.cicc.media.caton.cloud/master/cgtn-america.m3u8')
        self.assertEqual(build.normalize(channel, self.spec), (None, 'foreign_cgtn_stream'))
        self.assertIsNotNone(build.normalize(
            Channel('CCTV-4中文国际（亚）', 'https://tv.test/cctv4.m3u8'), self.spec)[0])

    def test_removed_or_permission_changed_source_not_restored(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            build.build(root, [self.spec], lambda s: ([Channel('CCTV-1', 'https://tv.test/1')], {'state': 'fetched', 'parsed': 1}))
            other = SourceSpec('backup', 'https://catalog.test/backup', True, rights_status='approved')
            report = build.build(root, [other], lambda s: ([Channel('吉林卫视', 'https://tv.test/jl')], {'state': 'fetched', 'parsed': 1}))
            self.assertEqual(report['addresses'], 1)
            self.assertNotIn('CCTV', (root / build.TXT).read_text(encoding='utf-8'))

    def test_empty_failure_leaves_output_untouched(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            with self.assertRaises(ValueError):
                build.build(root, [self.spec], lambda s: ([], {'state': 'fetch_failed', 'parsed': 0}))
            self.assertFalse((root / build.TXT).exists())

    def test_unchanged_run_does_not_rewrite_snapshot(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            fetcher = lambda s: ([Channel('CCTV-1', 'https://tv.test/1')], {'state': 'fetched', 'parsed': 1})
            build.build(root, [self.spec], fetcher)
            before = {name: (root / name).read_bytes() for name in build.FILES}
            build.build(root, [self.spec], fetcher)
            self.assertEqual(before, {name: (root / name).read_bytes() for name in build.FILES})

    def test_publish_rollback_restores_previous_bundle(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in build.FILES:
                (root / name).write_bytes(b'old')
            original = Path.replace
            def fail_last(path, destination):
                if str(path).endswith(build.REPORT + '.tmp'):
                    raise OSError('synthetic replacement failure')
                return original(path, destination)
            with patch.object(Path, 'replace', fail_last), self.assertRaises(OSError):
                build.atomic_snapshot(root, {name: b'new' for name in build.FILES})
            self.assertEqual([b'old'] * len(build.FILES), [(root / name).read_bytes() for name in build.FILES])

    def test_user_selected_exact_url_scope_unchanged(self):
        spec = SourceSpec('selection', 'https://catalog.test/list', True, rights_status='user_requested',
                          publication_urls=('https://tv.test/1',))
        self.assertIsNotNone(build.normalize(Channel('CCTV-1', 'https://tv.test/1'), spec)[0])
        self.assertIsNone(build.normalize(Channel('CCTV-2', 'https://tv.test/2'), spec)[0])


if __name__ == '__main__':
    unittest.main()
