"""Small regression tests for the educational phyphox analyzer."""
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from analyze_acceleration import analyse, load_measurements

SAMPLE = ('Time (s),Acceleration x (m/s^2),Acceleration y (m/s^2),'
          'Acceleration z (m/s^2)\n'
          '0,3,4,0\n'
          '1,0,0,10\n')


class TestAnalyzer(unittest.TestCase):
    def test_csv_and_zip_agree(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            csv_path = root / 'sample.csv'
            zip_path = root / 'sample.zip'
            csv_path.write_text(SAMPLE, encoding='utf-8')
            with ZipFile(zip_path, 'w') as archive:
                archive.writestr('Raw Data.csv', SAMPLE)
            csv_result = analyse(load_measurements(csv_path))[2]
            zip_result = analyse(load_measurements(zip_path))[2]
            self.assertEqual(csv_result, zip_result)
            self.assertEqual(csv_result['sample_count'], 2)
            self.assertEqual(csv_result['mean_m_s2'], 7.5)
            self.assertEqual(csv_result['peak_m_s2'], 10.0)
            self.assertEqual(csv_result['peak_time_s'], 1.0)

    def test_missing_column_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'bad.csv'
            path.write_text('Time (s),Acceleration x (m/s^2)\n0,1\n', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Missing required column'):
                analyse(load_measurements(path))


if __name__ == '__main__':
    unittest.main()
