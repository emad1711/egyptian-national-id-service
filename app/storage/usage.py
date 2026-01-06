# In-memory storage for API usage tracking
# Structure:
# {
#   "api_key": {
#       "count": int,
#       "window_start": float,
#       "total_requests": int
#   }
# }

usage_store = {}