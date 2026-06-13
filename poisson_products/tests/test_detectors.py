"""Tests for technology detectors."""

import unittest
from ..scanner.crawler import FileCrawler
from ..scanner.detectors.frontend import ReactDetector, VueDetector, NextJSDetector
from ..scanner.detectors.backend import LaravelDetector, PHPDetector


class TestReactDetector(unittest.TestCase):
    def test_no_react_no_detection(self):
        detector = ReactDetector()
        result = detector.detect([])
        self.assertIsNone(result)

    def test_no_files_returns_none(self):
        detector = ReactDetector()
        result = detector.detect([])
        self.assertIsNone(result)


class TestVueDetector(unittest.TestCase):
    def test_no_vue_no_detection(self):
        detector = VueDetector()
        result = detector.detect([])
        self.assertIsNone(result)


class TestLaravelDetector(unittest.TestCase):
    def test_no_laravel_no_detection(self):
        detector = LaravelDetector()
        result = detector.detect([])
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
