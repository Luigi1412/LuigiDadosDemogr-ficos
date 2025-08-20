#!/usr/bin/env python3
"""
Test module for the demographic data analyzer.
"""

import unittest
import pandas as pd
import numpy as np
from demographic_data_analyzer import calculate_demographic_data

class TestDemographicDataAnalyzer(unittest.TestCase):
    """
    Test cases for the demographic data analyzer.
    """
    
    def setUp(self):
        """
        Set up test data and run the analysis.
        """
        try:
            self.results = calculate_demographic_data(print_data=False)
        except FileNotFoundError:
            self.skipTest("CSV file not found - skipping tests")
    
    def test_race_count(self):
        """
        Test that race_count is a pandas Series with correct data type.
        """
        self.assertIsInstance(self.results['race_count'], pd.Series)
        self.assertTrue(len(self.results['race_count']) > 0)
    
    def test_average_age_men(self):
        """
        Test that average_age_men is a float and reasonable value.
        """
        self.assertIsInstance(self.results['average_age_men'], (int, float))
        self.assertTrue(18 <= self.results['average_age_men'] <= 80)
    
    def test_percentage_bachelors(self):
        """
        Test that percentage_bachelors is a float and reasonable percentage.
        """
        self.assertIsInstance(self.results['percentage_bachelors'], (int, float))
        self.assertTrue(0 <= self.results['percentage_bachelors'] <= 100)
    
    def test_higher_education_rich(self):
        """
        Test that higher_education_rich is a float and reasonable percentage.
        """
        self.assertIsInstance(self.results['higher_education_rich'], (int, float))
        self.assertTrue(0 <= self.results['higher_education_rich'] <= 100)
    
    def test_lower_education_rich(self):
        """
        Test that lower_education_rich is a float and reasonable percentage.
        """
        self.assertIsInstance(self.results['lower_education_rich'], (int, float))
        self.assertTrue(0 <= self.results['lower_education_rich'] <= 100)
    
    def test_min_work_hours(self):
        """
        Test that min_work_hours is an integer and reasonable value.
        """
        self.assertIsInstance(self.results['min_work_hours'], (int, np.integer))
        self.assertTrue(0 <= self.results['min_work_hours'] <= 168)
    
    def test_rich_percentage(self):
        """
        Test that rich_percentage is a float and reasonable percentage.
        """
        self.assertIsInstance(self.results['rich_percentage'], (int, float))
        self.assertTrue(0 <= self.results['rich_percentage'] <= 100)
    
    def test_highest_earning_country(self):
        """
        Test that highest_earning_country is a string.
        """
        self.assertIsInstance(self.results['highest_earning_country'], str)
        self.assertTrue(len(self.results['highest_earning_country']) > 0)
    
    def test_highest_earning_country_percentage(self):
        """
        Test that highest_earning_country_percentage is a float and reasonable percentage.
        """
        self.assertIsInstance(self.results['highest_earning_country_percentage'], (int, float))
        self.assertTrue(0 <= self.results['highest_earning_country_percentage'] <= 100)
    
    def test_top_IN_occupation(self):
        """
        Test that top_IN_occupation is a string.
        """
        self.assertIsInstance(self.results['top_IN_occupation'], str)
        self.assertTrue(len(self.results['top_IN_occupation']) > 0)
    
    def test_all_results_present(self):
        """
        Test that all expected results are present in the dictionary.
        """
        expected_keys = [
            'race_count', 'average_age_men', 'percentage_bachelors',
            'higher_education_rich', 'lower_education_rich', 'min_work_hours',
            'rich_percentage', 'highest_earning_country',
            'highest_earning_country_percentage', 'top_IN_occupation'
        ]
        
        for key in expected_keys:
            self.assertIn(key, self.results)
            self.assertIsNotNone(self.results[key])

def run_tests():
    """
    Run all tests and return results.
    """
    suite = unittest.TestLoader().loadTestsFromTestCase(TestDemographicDataAnalyzer)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    return result.wasSuccessful()

if __name__ == "__main__":
    success = run_tests()
    if success:
        print("\n✅ All tests passed!")
    else:
        print("\n❌ Some tests failed!")
