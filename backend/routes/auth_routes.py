from fastapi import APIRouter, Depends, HTTPException, status
from datetime import timedelta
from ..models import AdminLogin, AuthResponse, AdminUpdate
from ..auth import verify_password, create_access_token, get_current_user, ACCESS_TOKEN_EXPIRE_MINUTES
from ..database import DatabaseManager

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login", response_model=AuthResponse)
async def login(credentials: AdminLogin):
    """Admin login endpoint."""
    try:
        # Get admin user from database
        admin = await DatabaseManager.get_admin_user(credentials.username)
        
        if not admin or not verify_password(credentials.password, admin.password_hash):
            return AuthResponse(
                success=False,
                message="Invalid credentials"
            )
        
        # Create access token
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": admin.username}, expires_delta=access_token_expires
        )
        
        return AuthResponse(
            success=True,
            message="Login successful",
            access_token=access_token,
            token_type="bearer"
        )
        
    except Exception as e:
        return AuthResponse(
            success=False,
            message="Login failed"
        )

@router.post("/verify")
async def verify_token(current_user: dict = Depends(get_current_user)):
    """Verify token validity."""
    return {
        "valid": True,
        "username": current_user["username"]
    }

@router.post("/logout")
async def logout():
    """Logout endpoint (client-side token removal)."""
    return {"message": "Logged out successfully"}

@router.put("/credentials")
async def update_credentials(
    data: AdminUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update admin credentials."""
    try:
        updated_admin = await DatabaseManager.update_admin_credentials(
            current_user["username"], data
        )
        
        if updated_admin:
            return {
                "success": True,
                "message": "Credentials updated successfully"
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Failed to update credentials"
            )
            
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error updating credentials"
        )