# Changelog

All notable changes to Decorix are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- Added the `Retry` decorator with configurable retry attempts, exception types, delay, backoff, and maximum delay.
- Added the `Validate` decorator for checking conditions before function execution.
- Added the `Value` decorator for collecting callback results and passing them to decorated functions.
- Added the `Queue` component for scheduling function calls in a background worker thread.
- Added the `Timeout` decorator for limiting how long callers wait for function results.
- Added the `Limiter` component for limiting function calls within a configurable time window.
- Added per-key rate limiting to maintain independent call histories for different users or identifiers.
- Added `RateLimitError` for reporting rate-limit violations.
- Added validation for rate-limit options, including call count, time period, and key function.
- Added tests for rate limiting, key isolation, expiration, invalid options, unhashable keys, and thread safety.

### Changed

- Improved the organization of decorator control components.
- Updated project documentation to describe the available decorators and control features.
- Improved rate-limit test isolation so each test can use an independent limiter instance.

## [0.1.0] - Initial Development

### Added

- Added the initial hook management structure.
- Added `Before`, `After`, and `Finally` hooks.
- Added exception handling through `Handler`.
- Added the `Decorix` application class.
- Added user management functionality.
- Added custom exception classes.

### Changed

- Organized hook-related components into separate modules.
- Refactored the project into a modular package structure.
- Improved hook registration and execution management.