"""
API Schemas for Request/Response Validation
"""
from marshmallow import Schema, fields, validate, ValidationError


class ChatRequestSchema(Schema):
    """Schema for chat message requests"""
    message = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=500),
        error_messages={"required": "Message is required"}
    )
    user_id = fields.Int(
        required=True,
        validate=validate.Range(min=1),
        error_messages={"required": "User ID is required"}
    )


class RatingRequestSchema(Schema):
    """Schema for movie rating requests"""
    user_id = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )
    movie_id = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )
    rating = fields.Float(
        required=True,
        validate=validate.Range(min=1, max=5),
        error_messages={"required": "Rating must be between 1 and 5"}
    )


class MovieActionSchema(Schema):
    """Schema for movie actions (like, watch)"""
    user_id = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )


class DiscoverMoviesSchema(Schema):
    """Schema for discover movies request"""
    genre = fields.Str(validate=validate.Length(max=50))
    year = fields.Int(validate=validate.Range(min=1900, max=2100))
    sort_by = fields.Str(
        validate=validate.OneOf([
            'popularity.desc',
            'vote_average.desc',
            'release_date.desc'
        ])
    )
    page = fields.Int(validate=validate.Range(min=1, max=500))


class PersonalizedRecommendationsSchema(Schema):
    """Schema for personalized recommendations request"""
    user_id = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )
    page = fields.Int(validate=validate.Range(min=1, max=100))
    limit = fields.Int(validate=validate.Range(min=1, max=50))


# Response Schemas
class MovieSchema(Schema):
    """Schema for movie response"""
    id = fields.Int(required=True)
    title = fields.Str(required=True)
    poster = fields.Str(allow_none=True)
    backdrop = fields.Str(allow_none=True)
    rating = fields.Float()
    genres = fields.List(fields.Str())
    year = fields.Int(allow_none=True)
    overview = fields.Str(allow_none=True)
    runtime = fields.Int(allow_none=True)
    trailer = fields.Str(allow_none=True)


class ChatResponseSchema(Schema):
    """Schema for chat response"""
    reply = fields.Str(required=True)
    movies = fields.List(fields.Nested(MovieSchema))
    intent = fields.Str(required=True)
    entities = fields.Dict()
    trailer_url = fields.Str(allow_none=True)
    movie_title = fields.Str(allow_none=True)


class ErrorResponseSchema(Schema):
    """Schema for error responses"""
    error = fields.Str(required=True)
    details = fields.Str(allow_none=True)
    status_code = fields.Int(required=True)
