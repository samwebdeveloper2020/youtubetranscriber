import unittest
from unittest.mock import patch, MagicMock, mock_open
import os
import sys

# Add the current directory to the path so we can import our modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from transcript import extract_video_id, get_transcript
from summarizer import summarize_text


class TestVideoIdExtraction(unittest.TestCase):
    """Test cases for video ID extraction from YouTube URLs"""
    
    def test_extract_video_id_standard_youtube_url(self):
        """Test extraction from standard YouTube URL"""
        url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
        result = extract_video_id(url)
        self.assertEqual(result, "dQw4w9WgXcQ")
    
    def test_extract_video_id_youtube_with_additional_params(self):
        """Test extraction from YouTube URL with additional parameters"""
        url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=10s&list=PLrAXtmRdnEQy6nuLMt9JcaKUlwOF8CWVO"
        result = extract_video_id(url)
        self.assertEqual(result, "dQw4w9WgXcQ")
    
    def test_extract_video_id_short_youtube_url(self):
        """Test extraction from shortened youtu.be URL"""
        url = "https://youtu.be/dQw4w9WgXcQ"
        result = extract_video_id(url)
        self.assertEqual(result, "dQw4w9WgXcQ")
    
    def test_extract_video_id_short_url_with_params(self):
        """Test extraction from shortened URL with parameters"""
        url = "https://youtu.be/dQw4w9WgXcQ?t=10"
        result = extract_video_id(url)
        self.assertEqual(result, "dQw4w9WgXcQ")
    
    def test_extract_video_id_without_www(self):
        """Test extraction from YouTube URL without www"""
        url = "https://youtube.com/watch?v=dQw4w9WgXcQ"
        result = extract_video_id(url)
        self.assertEqual(result, "dQw4w9WgXcQ")
    
    def test_extract_video_id_invalid_url(self):
        """Test extraction from invalid URL returns None"""
        url = "https://example.com/video"
        result = extract_video_id(url)
        self.assertIsNone(result)
    
    def test_extract_video_id_empty_url(self):
        """Test extraction from empty URL returns None"""
        url = ""
        result = extract_video_id(url)
        self.assertIsNone(result)
    
    def test_extract_video_id_malformed_youtube_url(self):
        """Test extraction from malformed YouTube URL"""
        url = "https://www.youtube.com/watch"
        result = extract_video_id(url)
        self.assertIsNone(result)


class TestTranscriptFetching(unittest.TestCase):
    """Test cases for transcript fetching functionality"""
    
    @patch('transcript.YouTubeTranscriptApi')
    def test_get_transcript_success(self, mock_api_class):
        """Test successful transcript fetching"""
        # Mock the API response
        mock_api_instance = MagicMock()
        mock_api_class.return_value = mock_api_instance
        
        # Create mock transcript snippets
        mock_snippet1 = MagicMock()
        mock_snippet1.text = "Hello world"
        mock_snippet2 = MagicMock()
        mock_snippet2.text = "This is a test"
        
        mock_api_instance.fetch.return_value = [mock_snippet1, mock_snippet2]
        
        url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
        result = get_transcript(url)
        
        self.assertEqual(result, "Hello world This is a test")
        mock_api_instance.fetch.assert_called_once_with("dQw4w9WgXcQ")
    
    def test_get_transcript_invalid_url(self):
        """Test transcript fetching with invalid URL"""
        url = "https://example.com/invalid"
        result = get_transcript(url)
        self.assertEqual(result, "Invalid YouTube URL")
    
    @patch('transcript.YouTubeTranscriptApi')
    def test_get_transcript_api_error(self, mock_api_class):
        """Test transcript fetching when API raises an exception"""
        mock_api_instance = MagicMock()
        mock_api_class.return_value = mock_api_instance
        mock_api_instance.fetch.side_effect = Exception("Transcript not available")
        
        url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
        result = get_transcript(url)
        
        self.assertIn("Error fetching transcript: Transcript not available", result)
    
    @patch('transcript.YouTubeTranscriptApi')
    def test_get_transcript_empty_transcript(self, mock_api_class):
        """Test transcript fetching with empty transcript"""
        mock_api_instance = MagicMock()
        mock_api_class.return_value = mock_api_instance
        mock_api_instance.fetch.return_value = []
        
        url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
        result = get_transcript(url)
        
        self.assertEqual(result, "")


class TestSummarizer(unittest.TestCase):
    """Test cases for text summarization functionality"""
    
    @patch.dict(os.environ, {'OPENAI_API_KEY': 'test-api-key'})
    @patch('summarizer.LLMChain')
    @patch('summarizer.OpenAI')
    def test_summarize_text_bullet_style(self, mock_openai, mock_llm_chain):
        """Test text summarization with bullet style"""
        # Mock the chain and its run method
        mock_chain_instance = MagicMock()
        mock_chain_instance.run.return_value = "• Point 1\n• Point 2\n• Point 3"
        mock_llm_chain.return_value = mock_chain_instance
        
        test_text = "This is a long text that needs to be summarized into bullet points."
        result = summarize_text(test_text, "bullet")
        
        self.assertEqual(result, "• Point 1\n• Point 2\n• Point 3")
        mock_chain_instance.run.assert_called_once_with(text=test_text)
    
    @patch.dict(os.environ, {'OPENAI_API_KEY': 'test-api-key'})
    @patch('summarizer.LLMChain')
    @patch('summarizer.OpenAI')
    def test_summarize_text_paragraph_style(self, mock_openai, mock_llm_chain):
        """Test text summarization with paragraph style"""
        mock_chain_instance = MagicMock()
        mock_chain_instance.run.return_value = "This is a paragraph summary of the content."
        mock_llm_chain.return_value = mock_chain_instance
        
        test_text = "This is a long text that needs to be summarized into a paragraph."
        result = summarize_text(test_text, "paragraph")
        
        self.assertEqual(result, "This is a paragraph summary of the content.")
        mock_chain_instance.run.assert_called_once_with(text=test_text)
    
    @patch.dict(os.environ, {'OPENAI_API_KEY': 'test-api-key'})
    @patch('summarizer.LLMChain')
    @patch('summarizer.OpenAI')
    def test_summarize_text_qa_style(self, mock_openai, mock_llm_chain):
        """Test text summarization with Q&A style"""
        mock_chain_instance = MagicMock()
        mock_chain_instance.run.return_value = "Q: What is this about?\nA: This is a test summary."
        mock_llm_chain.return_value = mock_chain_instance
        
        test_text = "This is a long text that needs to be summarized in Q&A format."
        result = summarize_text(test_text, "qa")
        
        self.assertEqual(result, "Q: What is this about?\nA: This is a test summary.")
        mock_chain_instance.run.assert_called_once_with(text=test_text)
    
    @patch.dict(os.environ, {'OPENAI_API_KEY': 'test-api-key'})
    @patch('summarizer.OpenAI')
    def test_summarize_text_invalid_style(self, mock_openai):
        """Test text summarization with invalid style"""
        test_text = "This is a test text."
        result = summarize_text(test_text, "invalid_style")
        
        self.assertEqual(result, "Invalid summary style")
    
    @patch.dict(os.environ, {'OPENAI_API_KEY': 'test-api-key'})
    @patch('summarizer.LLMChain')
    @patch('summarizer.OpenAI')
    def test_summarize_text_chain_exception(self, mock_openai, mock_llm_chain):
        """Test text summarization when chain raises an exception"""
        mock_chain_instance = MagicMock()
        mock_chain_instance.run.side_effect = Exception("API Error")
        mock_llm_chain.return_value = mock_chain_instance
        
        test_text = "This is a test text."
        
        # The function doesn't handle exceptions, so it should raise
        with self.assertRaises(Exception):
            summarize_text(test_text, "bullet")


class TestIntegration(unittest.TestCase):
    """Integration tests for the complete workflow"""
    
    @patch('transcript.YouTubeTranscriptApi')
    @patch.dict(os.environ, {'OPENAI_API_KEY': 'test-api-key'})
    @patch('summarizer.LLMChain')
    @patch('summarizer.OpenAI')
    def test_full_workflow_success(self, mock_openai, mock_llm_chain, mock_api_class):
        """Test the complete workflow from URL to summary"""
        # Mock transcript fetching
        mock_api_instance = MagicMock()
        mock_api_class.return_value = mock_api_instance
        
        mock_snippet = MagicMock()
        mock_snippet.text = "This is a video about testing Python applications."
        mock_api_instance.fetch.return_value = [mock_snippet]
        
        # Mock summarization
        mock_chain_instance = MagicMock()
        mock_chain_instance.run.return_value = "• Video explains Python testing\n• Shows best practices"
        mock_llm_chain.return_value = mock_chain_instance
        
        # Test the workflow
        url = "https://www.youtube.com/watch?v=test123"
        transcript = get_transcript(url)
        summary = summarize_text(transcript, "bullet")
        
        self.assertEqual(transcript, "This is a video about testing Python applications.")
        self.assertEqual(summary, "• Video explains Python testing\n• Shows best practices")


if __name__ == '__main__':
    # Create a test suite
    suite = unittest.TestLoader().loadTestsFromModule(sys.modules[__name__])
    
    # Run the tests with verbose output
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Exit with appropriate code
    sys.exit(0 if result.wasSuccessful() else 1)
