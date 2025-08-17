from routes.auth_routes import router as auth_router
from routes.portfolio_routes import router as portfolio_routes

# Export routers for easy import
auth = auth_router
portfolio = portfolio_routes
