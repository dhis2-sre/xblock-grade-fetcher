# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased](https://github.com/dhis2-sre/xblock-grade-fetcher/compare/v0.6.0...HEAD)

## [v0.6.0](https://github.com/dhis2-sre/xblock-grade-fetcher/compare/v1...v0.6.0) - 2026-12-16
 - Send the API key to the grader endpoint also when no Authentication Endpoint is set
 - Compatible with Open edX Teak (from eduNEXT)
 - Load static files without pkg_resources, which setuptools 81 and later no longer ship
 - CI tests Teak (Python 3.11, Django 4.2) and Ulmo (Python 3.12, Django 5.2)
 - Package metadata gives the license as MIT, as in LICENSE (it said AGPL v3)
 - No PyPI publishing workflow; install from this repository

## [v0.2](https://github.com/appsembler/xblock-grade-fetcher/compare/v0.1..v0.2) - 2022-03-08
 - First release to be published to PyPi
 - ⚠️ breaking change: cleaner pip name xblock-grade-fetcher
 - Add french translations
 - support multiple auth endpoints

## [0.1](https://github.com/appsembler/xblock-grade-fetcher/commits/v0.1) - 2022-03-01
 - First release to be published to GitHub releases (no pypi yet)
 - Starting changelog
