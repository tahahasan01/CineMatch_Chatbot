"""
Integration tests for API endpoints
"""
import pytest
import json
from app import app, db


@pytest.fixture
def client():
    """Create test client"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


@pytest.fixture
def sample_user():
    """Create sample user for testing"""
    return {
        'user_id': 999,
        'username': 'test_user'
    }


class TestHealthEndpoint:
    """Test health check endpoint"""
    
    def test_health_check(self, client):
        """Test health endpoint returns 200"""
        response = client.get('/api/health')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'healthy'
        assert 'timestamp' in data


class TestChatEndpoint:
    """Test chat endpoint"""
    
    def test_chat_with_valid_message(self, client, sample_user):
        """Test chat with valid message"""
        response = client.post('/api/chat', json={
            'message': 'recommend action movies',
            'user_id': sample_user['user_id']
        })
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'reply' in data
        assert 'movies' in data
        assert 'intent' in data
    
    def test_chat_with_empty_message(self, client, sample_user):
        """Test chat with empty message returns 400"""
        response = client.post('/api/chat', json={
            'message': '',
            'user_id': sample_user['user_id']
        })
        assert response.status_code == 400
    
    def test_chat_without_user_id(self, client):
        """Test chat without user_id returns 400"""
        response = client.post('/api/chat', json={
            'message': 'show me horror movies'
        })
        assert response.status_code == 400
    
    def test_chat_with_long_message(self, client, sample_user):
        """Test chat with message exceeding max length"""
        long_message = 'x' * 501
        response = client.post('/api/chat', json={
            'message': long_message,
            'user_id': sample_user['user_id']
        })
        assert response.status_code == 400


class TestRatingEndpoint:
    """Test rating endpoint"""
    
    def test_rate_movie_valid(self, client, sample_user):
        """Test rating a movie with valid data"""
        response = client.post('/api/rate', json={
            'user_id': sample_user['user_id'],
            'movie_id': 550,  # Fight Club
            'rating': 4.5
        })
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['success'] == True
    
    def test_rate_movie_invalid_rating_low(self, client, sample_user):
        """Test rating with value below 1"""
        response = client.post('/api/rate', json={
            'user_id': sample_user['user_id'],
            'movie_id': 550,
            'rating': 0.5
        })
        assert response.status_code == 400
    
    def test_rate_movie_invalid_rating_high(self, client, sample_user):
        """Test rating with value above 5"""
        response = client.post('/api/rate', json={
            'user_id': sample_user['user_id'],
            'movie_id': 550,
            'rating': 5.5
        })
        assert response.status_code == 400


class TestMovieActions:
    """Test movie action endpoints (like, watch)"""
    
    def test_like_movie(self, client, sample_user):
        """Test liking a movie"""
        response = client.post(f'/api/movie/550/like', json={
            'user_id': sample_user['user_id']
        })
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['success'] == True
    
    def test_unlike_movie(self, client, sample_user):
        """Test unliking a movie"""
        # First like it
        client.post(f'/api/movie/550/like', json={
            'user_id': sample_user['user_id']
        })
        
        # Then unlike
        response = client.post(f'/api/movie/550/unlike', json={
            'user_id': sample_user['user_id']
        })
        assert response.status_code == 200
    
    def test_watch_movie(self, client, sample_user):
        """Test marking movie as watched"""
        response = client.post(f'/api/movie/550/watch', json={
            'user_id': sample_user['user_id']
        })
        assert response.status_code == 200


class TestPersonalizedRecommendations:
    """Test personalized recommendations endpoint"""
    
    def test_get_recommendations_new_user(self, client):
        """Test recommendations for new user with no history"""
        response = client.get('/api/personalized-recommendations?user_id=99999')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'movies' in data
        # Should return empty or trending movies
        assert isinstance(data['movies'], list)
    
    def test_get_recommendations_with_pagination(self, client, sample_user):
        """Test recommendations with pagination parameters"""
        response = client.get(
            f'/api/personalized-recommendations?user_id={sample_user["user_id"]}&page=1&limit=5'
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert len(data['movies']) <= 5


class TestDiscoverEndpoint:
    """Test discover movies endpoint"""
    
    def test_discover_by_genre(self, client):
        """Test discovering movies by genre"""
        response = client.get('/api/movies/discover?genre=Action')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'movies' in data
        assert isinstance(data['movies'], list)
    
    def test_discover_by_year(self, client):
        """Test discovering movies by year"""
        response = client.get('/api/movies/discover?year=2020')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'movies' in data
    
    def test_discover_with_multiple_filters(self, client):
        """Test discovering with genre and year"""
        response = client.get('/api/movies/discover?genre=Horror&year=2022')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'movies' in data


class TestErrorHandling:
    """Test error handling"""
    
    def test_404_endpoint(self, client):
        """Test non-existent endpoint returns 404"""
        response = client.get('/api/nonexistent')
        assert response.status_code == 404
    
    def test_method_not_allowed(self, client):
        """Test wrong HTTP method"""
        response = client.get('/api/chat')  # Should be POST
        assert response.status_code == 405
