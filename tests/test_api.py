"""
Unit tests for API endpoints
"""
import pytest
import json


class TestChatEndpoint:
    """Tests for /api/chat endpoint"""
    
    def test_chat_success(self, client):
        """Test successful chat request"""
        response = client.post(
            '/api/chat',
            data=json.dumps({
                'message': 'recommend action movies',
                'user_id': 1
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'reply' in data
        assert 'movies' in data
        assert 'intent' in data
    
    def test_chat_missing_message(self, client):
        """Test chat with missing message field"""
        response = client.post(
            '/api/chat',
            data=json.dumps({'user_id': 1}),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_chat_empty_message(self, client):
        """Test chat with empty message"""
        response = client.post(
            '/api/chat',
            data=json.dumps({'message': '', 'user_id': 1}),
            content_type='application/json'
        )
        
        assert response.status_code == 400
    
    def test_chat_too_long_message(self, client):
        """Test chat with message exceeding max length"""
        long_message = 'a' * 501  # Max is 500
        response = client.post(
            '/api/chat',
            data=json.dumps({'message': long_message, 'user_id': 1}),
            content_type='application/json'
        )
        
        assert response.status_code == 400
    
    def test_chat_default_user_id(self, client):
        """Test chat with default user_id"""
        response = client.post(
            '/api/chat',
            data=json.dumps({'message': 'trending movies'}),
            content_type='application/json'
        )
        
        assert response.status_code == 200


class TestRatingEndpoint:
    """Tests for /api/rate endpoint"""
    
    def test_rate_success(self, client):
        """Test successful rating"""
        response = client.post(
            '/api/rate',
            data=json.dumps({
                'user_id': 1,
                'movie_id': 550,
                'rating': 4.5
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['success'] is True
    
    def test_rate_missing_fields(self, client):
        """Test rating with missing fields"""
        response = client.post(
            '/api/rate',
            data=json.dumps({'user_id': 1}),
            content_type='application/json'
        )
        
        assert response.status_code == 400
    
    def test_rate_invalid_rating(self, client):
        """Test rating with invalid value"""
        response = client.post(
            '/api/rate',
            data=json.dumps({
                'user_id': 1,
                'movie_id': 550,
                'rating': 6.0  # Max is 5
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 400
    
    def test_rate_negative_rating(self, client):
        """Test rating with negative value"""
        response = client.post(
            '/api/rate',
            data=json.dumps({
                'user_id': 1,
                'movie_id': 550,
                'rating': -1
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 400


class TestMovieActionEndpoints:
    """Tests for like/unlike/watch endpoints"""
    
    def test_like_movie(self, client):
        """Test liking a movie"""
        response = client.post(
            '/api/movie/550/like',
            data=json.dumps({'user_id': 1}),
            content_type='application/json'
        )
        
        assert response.status_code in [200, 201]
    
    def test_unlike_movie(self, client):
        """Test unliking a movie"""
        # First like it
        client.post(
            '/api/movie/550/like',
            data=json.dumps({'user_id': 1}),
            content_type='application/json'
        )
        
        # Then unlike it
        response = client.post(
            '/api/movie/550/unlike',
            data=json.dumps({'user_id': 1}),
            content_type='application/json'
        )
        
        assert response.status_code == 200
    
    def test_watch_movie(self, client):
        """Test marking movie as watched"""
        response = client.post(
            '/api/movie/550/watch',
            data=json.dumps({'user_id': 1}),
            content_type='application/json'
        )
        
        assert response.status_code in [200, 201]


class TestErrorHandling:
    """Tests for error handling"""
    
    def test_404_error(self, client):
        """Test 404 error"""
        response = client.get('/api/nonexistent')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_rate_limit(self, client):
        """Test rate limiting"""
        # Make many requests quickly
        for _ in range(35):  # Limit is 30 per minute for chat
            client.post(
                '/api/chat',
                data=json.dumps({'message': 'test'}),
                content_type='application/json'
            )
        
        # Next request should be rate limited
        response = client.post(
            '/api/chat',
            data=json.dumps({'message': 'test'}),
            content_type='application/json'
        )
        
        assert response.status_code == 429


class TestValidation:
    """Tests for input validation"""
    
    def test_invalid_json(self, client):
        """Test with invalid JSON"""
        response = client.post(
            '/api/chat',
            data='invalid json',
            content_type='application/json'
        )
        
        assert response.status_code in [400, 500]
    
    def test_invalid_user_id(self, client):
        """Test with invalid user_id"""
        response = client.post(
            '/api/rate',
            data=json.dumps({
                'user_id': -1,  # Negative user_id
                'movie_id': 550,
                'rating': 4
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 400
    
    def test_invalid_movie_id(self, client):
        """Test with invalid movie_id"""
        response = client.post(
            '/api/rate',
            data=json.dumps({
                'user_id': 1,
                'movie_id': 0,  # Invalid movie_id
                'rating': 4
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 400
