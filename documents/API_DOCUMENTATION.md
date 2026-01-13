# CineMatch AI - API Documentation

## Base URL
```
Development: http://localhost:5000/api
Production: https://your-domain.com/api
```

## Authentication
Currently, the API uses user_id for identification. Future versions will implement JWT authentication.

## Rate Limiting
- Default: 60 requests per minute per IP
- Chat endpoint: 10 requests per minute per IP
- Health endpoint: No rate limit

## Common Headers
```
Content-Type: application/json
Accept: application/json
```

---

## Endpoints

### Health Check
**GET** `/health`

Check if the API is running.

**Response**
```json
{
  "status": "healthy",
  "timestamp": "2026-01-13T10:30:00Z",
  "version": "1.0.0"
}
```

---

### Chat - Send Message
**POST** `/chat`

Send a message to the chatbot and get movie recommendations.

**Request Body**
```json
{
  "message": "recommend action movies from 2020",
  "user_id": 1
}
```

**Parameters**
- `message` (string, required): User message (1-500 characters)
- `user_id` (integer, required): User identifier (min: 1)

**Response**
```json
{
  "reply": "Here are some great action movies from 2020! 🍿",
  "movies": [
    {
      "id": 724989,
      "title": "Tenet",
      "poster": "https://image.tmdb.org/t/p/w500/...",
      "backdrop": "https://image.tmdb.org/t/p/original/...",
      "rating": 7.4,
      "genres": ["Action", "Thriller", "Science Fiction"],
      "year": 2020,
      "overview": "Armed with only one word...",
      "runtime": 150,
      "trailer": null
    }
  ],
  "intent": "year_search",
  "entities": {
    "year": 2020,
    "genre": "action"
  }
}
```

**Error Responses**
- `400 Bad Request`: Invalid message or user_id
- `429 Too Many Requests`: Rate limit exceeded
- `500 Internal Server Error`: Server error

---

### Rate Movie
**POST** `/rate`

Submit a rating for a movie.

**Request Body**
```json
{
  "user_id": 1,
  "movie_id": 550,
  "rating": 4.5
}
```

**Parameters**
- `user_id` (integer, required): User identifier
- `movie_id` (integer, required): TMDb movie ID
- `rating` (float, required): Rating value (1.0 - 5.0)

**Response**
```json
{
  "success": true,
  "message": "Rating saved successfully"
}
```

---

### Like Movie
**POST** `/movie/{movie_id}/like`

Mark a movie as liked.

**URL Parameters**
- `movie_id` (integer): TMDb movie ID

**Request Body**
```json
{
  "user_id": 1
}
```

**Response**
```json
{
  "success": true,
  "message": "Movie liked successfully"
}
```

---

### Unlike Movie
**POST** `/movie/{movie_id}/unlike`

Remove like from a movie.

**URL Parameters**
- `movie_id` (integer): TMDb movie ID

**Request Body**
```json
{
  "user_id": 1
}
```

**Response**
```json
{
  "success": true,
  "message": "Movie unliked successfully"
}
```

---

### Mark as Watched
**POST** `/movie/{movie_id}/watch`

Mark a movie as watched.

**URL Parameters**
- `movie_id` (integer): TMDb movie ID

**Request Body**
```json
{
  "user_id": 1
}
```

**Response**
```json
{
  "success": true,
  "message": "Movie marked as watched"
}
```

---

### Get Movie Details
**GET** `/movie/{movie_id}`

Get detailed information about a specific movie.

**URL Parameters**
- `movie_id` (integer): TMDb movie ID

**Response**
```json
{
  "id": 550,
  "title": "Fight Club",
  "poster": "https://image.tmdb.org/t/p/w500/...",
  "backdrop": "https://image.tmdb.org/t/p/original/...",
  "rating": 8.4,
  "genres": ["Drama"],
  "year": 1999,
  "overview": "A ticking-time-bomb insomniac...",
  "runtime": 139,
  "director": "David Fincher",
  "cast": ["Brad Pitt", "Edward Norton", "Helena Bonham Carter"],
  "trailer": "https://youtube.com/watch?v=..."
}
```

---

### Discover Movies
**GET** `/movies/discover`

Discover movies with filters.

**Query Parameters**
- `genre` (string, optional): Genre name (e.g., "Action", "Comedy")
- `year` (integer, optional): Release year (1900-2100)
- `sort_by` (string, optional): Sort order
  - `popularity.desc` (default)
  - `vote_average.desc`
  - `release_date.desc`
- `page` (integer, optional): Page number (1-500)

**Example Request**
```
GET /movies/discover?genre=Horror&year=2022&sort_by=vote_average.desc&page=1
```

**Response**
```json
{
  "movies": [
    {
      "id": 646389,
      "title": "Plane",
      "poster": "...",
      "rating": 6.9,
      "genres": ["Action", "Thriller"],
      "year": 2023
    }
  ],
  "page": 1,
  "total_pages": 10
}
```

---

### Personalized Recommendations
**GET** `/personalized-recommendations`

Get personalized movie recommendations based on user's history.

**Query Parameters**
- `user_id` (integer, required): User identifier
- `page` (integer, optional): Page number (default: 1)
- `limit` (integer, optional): Results per page (default: 10, max: 50)

**Example Request**
```
GET /personalized-recommendations?user_id=1&page=1&limit=10
```

**Response**
```json
{
  "movies": [
    {
      "id": 278,
      "title": "The Shawshank Redemption",
      "poster": "...",
      "rating": 8.7,
      "genres": ["Drama", "Crime"],
      "year": 1994,
      "predicted_rating": 4.8
    }
  ]
}
```

**How it Works**
1. Analyzes user's ratings, likes, and watch history
2. Uses hybrid recommendation (60% collaborative + 40% content-based)
3. Boosts movies matching user's preferred genres
4. Considers recent search queries
5. Returns empty array for new users with no history

---

## Error Response Format

All errors follow this format:

```json
{
  "error": "Error message",
  "details": "Additional details (optional)",
  "status_code": 400
}
```

**Common Status Codes**
- `400 Bad Request`: Invalid input parameters
- `404 Not Found`: Resource not found
- `405 Method Not Allowed`: Wrong HTTP method
- `429 Too Many Requests`: Rate limit exceeded
- `500 Internal Server Error`: Server error
- `503 Service Unavailable`: External API unavailable

---

## Supported Movie Intents

The chatbot recognizes these intents:

1. **Genre Search**: "show me horror movies", "recommend comedy"
2. **Year Search**: "movies from 2020", "90s action films"
3. **Trending**: "what's trending", "popular movies"
4. **Actor Search**: "movies with Tom Hanks"
5. **Similar Movies**: "movies like Inception"
6. **Recommendations**: "recommend something", "what should I watch"
7. **Trailer**: "play trailer for Top Gun"
8. **Title Search**: "find Interstellar"

---

## Supported Genres

- Action
- Comedy
- Drama
- Horror
- Thriller
- Romance
- Science Fiction (sci-fi)
- Fantasy
- Animation
- Documentary
- Crime
- Mystery
- Adventure
- Family
- Musical
- War
- Western
- Biography
- History

---

## Rate Limits

| Endpoint | Limit | Window |
|----------|-------|--------|
| `/chat` | 10 req | 1 min |
| `/rate` | 20 req | 1 min |
| `/movie/*` | 60 req | 1 min |
| Other | 60 req | 1 min |

Exceeded limits return `429 Too Many Requests` with retry-after header.

---

## Caching

- Movie details: 2 hours
- Discover results: 1 hour
- Recommendations: 10 minutes
- Trending movies: 1 hour

Cache headers are included in responses:
```
X-Cache-Status: HIT|MISS|EXPIRED
Cache-Control: public, max-age=3600
```

---

## Best Practices

1. **Cache responses** on client side
2. **Implement retry logic** with exponential backoff
3. **Handle rate limits** gracefully
4. **Validate input** before sending
5. **Use pagination** for large result sets
6. **Include user_id** in all requests for personalization

---

## Example Client Code

### JavaScript/TypeScript
```typescript
const API_BASE_URL = 'http://localhost:5000/api';

async function sendChatMessage(message: string, userId: number) {
  try {
    const response = await fetch(`${API_BASE_URL}/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ message, user_id: userId }),
    });

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error('Chat error:', error);
    throw error;
  }
}

// Usage
const result = await sendChatMessage('recommend sci-fi movies', 1);
console.log(result.movies);
```

### Python
```python
import requests

API_BASE_URL = 'http://localhost:5000/api'

def send_chat_message(message: str, user_id: int):
    response = requests.post(
        f'{API_BASE_URL}/chat',
        json={'message': message, 'user_id': user_id}
    )
    response.raise_for_status()
    return response.json()

# Usage
result = send_chat_message('recommend sci-fi movies', 1)
print(result['movies'])
```

---

## Versioning

Current API version: **v1**

Future versions will be available at `/v2/`, `/v3/`, etc.

---

## Support

For issues or questions:
- GitHub Issues: https://github.com/tahahasan01/CineMatch_Chatbot/issues
- Email: support@cinematch.example.com
