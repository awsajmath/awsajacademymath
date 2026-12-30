"""Unit checks for lessons/_kit/drive_export.py (the Drive upload sorter).

Run from the repo root:  python3 lessons/_kit/tests/drive_export_test.py
(or: python3 -m pytest lessons/_kit/tests/drive_export_test.py)

Reads the repo only; writes nothing.
"""
import csv
import os
import sys
import tempfile
import unittest

KIT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, KIT)
import drive_export as de  # noqa: E402

YEAR3_DRIVE = [
    '01 Autumn Block 1 - Place value', '02 Autumn Block 2 - Addition and subtraction',
    '03 Autumn Block 3 - Multiplication and division', '04 Spring Block 1 - Multiplication and division B',
    '05 Spring Block 2 - Length and perimeter', '06 Spring Block 3 - Fractions A',
    '07 Spring Block 4 - Mass and capacity', '08 Summer Block 1 - Fractions B', '09 Summer Block 2 - Money',
    '10 Summer Block 3 - Time', '11 Summer Block 4 - Shape', '12 Summer Block 5 - Statistics',
]


class DriveExportTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ex = de.Export().build()

    def test_paths_unique(self):
        paths = [r['Drive folder path'] + '/' + r['Drive file name'] for r in self.ex.rows]
        dups = sorted({p for p in paths if paths.count(p) > 1}) if len(set(paths)) != len(paths) else []
        self.assertEqual(dups, [])
        self.assertEqual(len(set(paths)), len(paths))

    def test_paths_unique_ignoring_case(self):
        paths = [(r['Drive folder path'] + '/' + r['Drive file name']).lower() for r in self.ex.rows]
        self.assertEqual(len(set(paths)), len(paths))

    def test_sources_unique(self):
        srcs = [r['source path'] for r in self.ex.rows if not r['source path'].startswith('generated')]
        self.assertEqual(len(set(srcs)), len(srcs))

    def test_every_lesson_mapped(self):
        self.assertGreater(len(self.ex.lessons), 0)
        unmapped = [r['slug'] for r in self.ex.lessons if not r['mapped']]
        self.assertEqual(unmapped, [])
        self.assertEqual(self.ex.issues.get('unmapped block', []), [])

    def test_every_lesson_has_its_practice_sheet(self):
        have = {r['source path'] for r in self.ex.rows if r['kind'] == 'lesson-sheet'}
        missing = [r['slug'] for r in self.ex.lessons if 'lessons/%s/sheet.pdf' % r['slug'] not in have]
        self.assertEqual(missing, [])

    def test_every_footer_block_in_map(self):
        blocks = self.ex.blocks['blocks']
        keys = {r['block'] for r in self.ex.lessons if r['how'] in ('guess', 'seen on Drive')}
        self.assertEqual(sorted(k for k in keys if k not in blocks), [])

    def test_lessons_sit_in_grade_and_unit(self):
        for r in self.ex.rows:
            if not r['kind'].startswith('lesson-'):
                continue
            parts = r['Drive folder path'].split('/')
            if parts[0] != de.LESSONS_TOP:
                continue                      # review lessons go to the Intervention pathway
            self.assertEqual(len(parts), 4, r['Drive folder path'])
            self.assertEqual(parts[1], de.GRADE_FOLDER[r['grade']])
            self.assertTrue(parts[3][:2].isdigit(), parts[3])
            self.assertTrue(r['Drive file name'].startswith((parts[3][:12], 'Lesson ' + parts[3][:2] + ' - ')), r['Drive file name'])

    def test_lessons_and_assessments_share_unit_folders(self):
        lessons = {tuple(r['Drive folder path'].split('/')[1:3]) for r in self.ex.rows if r['Drive folder path'].startswith(de.LESSONS_TOP)}
        units = {tuple(r['Drive folder path'].split('/')[1:3]) for r in self.ex.rows if r['kind'] == 'unit-assessment'}
        self.assertEqual(sorted(units - lessons), [])

    def test_calendars_point_to_files(self):
        self.assertEqual(self.ex.issues.get('calendar item with no place on Drive', []), [])

    def test_windows_can_open_every_path(self):
        root = 'G:/Shared drives/Awsaj Elementary Curriclum Hub/Math Curriculum PK-5/%s/' % de.ROOT_NAME
        self.assertEqual([p for p in (root + r['Drive folder path'] + '/' + r['Drive file name'] for r in self.ex.rows) if len(p) > 259], [])

    def test_year3_matches_drive(self):
        y3 = sorted(b['folder'] for k, b in self.ex.blocks['blocks'].items() if k.startswith('Year 3 '))
        self.assertEqual(y3, YEAR3_DRIVE)

    def test_names_drive_safe(self):
        bad = []
        for r in self.ex.rows:
            for part in r['Drive folder path'].split('/') + [r['Drive file name']]:
                if de.name_problems(part):
                    bad.append(part)
        self.assertEqual(sorted(set(bad)), [])

    def test_block_folder_names_drive_safe(self):
        names = [b['folder'] for b in self.ex.blocks['blocks'].values()] + [self.ex.blocks['custom_folder']['folder']]
        self.assertEqual([n for n in names if de.name_problems(n)], [])

    def test_file_extensions(self):
        for r in self.ex.rows:
            ext = os.path.splitext(r['Drive file name'])[1]
            self.assertEqual(ext, os.path.splitext(r['source path'])[1] if not r['source path'].startswith('generated') else '.csv' if r['kind'] == 'pathway-steps' else '.xlsx')

    def test_no_test_word_in_names(self):
        """Names say "assessment", never the noun "test"."""
        for r in self.ex.rows:
            for part in r['Drive folder path'].split('/') + [r['Drive file name']]:
                self.assertNotRegex(part.lower(), r'\btests?\b', part)

    def test_safe_name(self):
        cases = {
            'What is area?': 'What is area',
            'Place value: tenths': 'Place value - tenths',
            '10 / 100 / 1,000 more or less': '10, 100, 1,000 more or less',
            'Find 1/10 of a number': 'Find 1⁄10 of a number',
            '  Dots and spaces.. ': 'Dots and spaces',
            'Money (US: dollars & cents)': 'Money (US dollars and cents)',
            'a<b>c|d\\e"f': "a-b-c-d-e'f",
        }
        for raw, want in cases.items():
            self.assertEqual(de.safe_name(raw), want)
            self.assertEqual(de.name_problems(de.safe_name(raw)), [])

    def test_name_problems(self):
        for bad in ['a/b', 'a:b', 'a?', ' lead', 'trail ', 'dot.', '.dot', '']:
            self.assertTrue(de.name_problems(bad), bad)

    def test_manifest_columns(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'm.csv')
            self.ex.write_manifest(p)
            with open(p, encoding='utf-8') as f:
                rows = list(csv.reader(f))
        self.assertEqual(rows[0], ['source path', 'Drive folder path', 'Drive file name', 'kind', 'grade', 'year', 'block', 'step'])
        self.assertEqual(len(rows) - 1, len(self.ex.rows))

    def test_stage_refuses_repo(self):
        with self.assertRaises(SystemExit):
            self.ex.stage(os.path.join(self.ex.root, 'drive-stage'))


if __name__ == '__main__':
    unittest.main(verbosity=1)
