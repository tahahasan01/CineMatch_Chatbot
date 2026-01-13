"""
Input validation schemas using Marshmallow
"""
from marshmallow import Schema, fields, validate, ValidationError as MarshmallowValidationError


class ChatMessageSchema(Schema):
    """Schema for chat message validation"""
    message = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=500),
        error_messages={
            'required': 'Message is required',
            'invalid': 'Message must be a string'
        }
    )
    user_id = fields.Int(
        required=False,
        validate=validate.Range(min=1),
        missing=1,
        error_messages={'invalid': 'User ID must be a positive integer'}
    )


class RatingSchema(Schema):
    """Schema for movie rating validation"""
    user_id = fields.Int(
        required=True,
        validate=validate.Range(min=1),
        error_messages={
            'required': 'User ID is required',
            'invalid': 'User ID must be a positive integer'
        }
    )
    movie_id = fields.Int(
        required=True,
        validate=validate.Range(min=1),
        error_messages={
            'required': 'Movie ID is required',
            'invalid': 'Movie ID must be a positive integer'
        }
    )
    rating = fields.Float(
        required=True,
        validate=validate.Range(min=1, max=5),
        error_messages={
            'required': 'Rating is required',
            'invalid': 'Rating must be between 1 and 5'
        }
    )


class MovieActionSchema(Schema):
    """Schema for movie actions (like, watch)"""
    user_id = fields.Int(
        required=True,
        validate=validate.Range(min=1),
        error_messages={
            'required': 'User ID is required',
            'invalid': 'User ID must be a positive integer'
        }
    )


class PaginationSchema(Schema):
    """Schema for pagination parameters"""
    page = fields.Int(
        missing=1,
        validate=validate.Range(min=1, max=1000),
        error_messages={'invalid': 'Page must be between 1 and 1000'}
    )
    limit = fields.Int(
        missing=10,
        validate=validate.Range(min=1, max=100),
        error_messages={'invalid': 'Limit must be between 1 and 100'}
    )


class SearchSchema(Schema):
    """Schema for search parameters"""
    query = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=200),
        error_messages={
            'required': 'Search query is required',
            'invalid': 'Query must be a string'
        }
    )
    page = fields.Int(
        missing=1,
        validate=validate.Range(min=1, max=100)
    )


class DiscoverSchema(Schema):
    """Schema for movie discovery parameters"""
    genre = fields.Str(
        validate=validate.Length(max=50),
        allow_none=True
    )
    year = fields.Int(
        validate=validate.Range(min=1900, max=2030),
        allow_none=True
    )
    sort_by = fields.Str(
        validate=validate.OneOf([
            'popularity.desc', 'popularity.asc',
            'vote_average.desc', 'vote_average.asc',
            'release_date.desc', 'release_date.asc'
        ]),
        allow_none=True
    )
    page = fields.Int(
        missing=1,
        validate=validate.Range(min=1, max=500)
    )
