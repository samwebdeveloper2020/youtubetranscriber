# Testing

This project includes comprehensive unit tests to ensure reliability and maintainability.

## Running Tests

### Using unittest (built-in)

```bash
python -m unittest test_youtube_summarizer -v
```

### Using pytest (recommended)

```bash
pytest test_youtube_summarizer.py -v
```

### Using the test runner script

```bash
python run_tests.py
```

## Test Coverage

The test suite covers:

### 1. Video ID Extraction (`TestVideoIdExtraction`)

- ✅ Standard YouTube URLs (`https://www.youtube.com/watch?v=...`)
- ✅ YouTube URLs with additional parameters
- ✅ Shortened YouTube URLs (`https://youtu.be/...`)
- ✅ URLs without www prefix
- ✅ Invalid URLs (should return None)
- ✅ Empty URLs
- ✅ Malformed YouTube URLs

### 2. Transcript Fetching (`TestTranscriptFetching`)

- ✅ Successful transcript fetching
- ✅ Invalid URL handling
- ✅ API error handling
- ✅ Empty transcript handling

### 3. Text Summarization (`TestSummarizer`)

- ✅ Bullet point style summaries
- ✅ Paragraph style summaries
- ✅ Q&A style summaries
- ✅ Invalid style handling
- ✅ API error handling

### 4. Integration Tests (`TestIntegration`)

- ✅ Complete workflow from URL to summary

## Test Structure

```
test_youtube_summarizer.py      # Main test file
run_tests.py                    # Test runner script
pytest.ini                     # Pytest configuration
```

## Mocking

The tests use Python's `unittest.mock` to:

- Mock YouTube Transcript API calls
- Mock OpenAI/LangChain API calls
- Mock environment variables
- Simulate error conditions

This ensures tests run quickly and don't require:

- Actual YouTube API access
- OpenAI API key
- Internet connection

## Adding New Tests

When adding new features, please:

1. Add corresponding test cases
2. Follow the naming convention: `test_feature_name`
3. Use descriptive docstrings
4. Mock external dependencies
5. Test both success and error cases

Example:

```python
def test_new_feature_success(self):
    """Test successful execution of new feature"""
    # Arrange
    input_data = "test input"

    # Act
    result = new_feature(input_data)

    # Assert
    self.assertEqual(result, "expected output")
```
