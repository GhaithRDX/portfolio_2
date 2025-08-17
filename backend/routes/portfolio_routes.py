from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from ..models import *
from ..auth import get_current_user
from ..database import DatabaseManager

router = APIRouter(tags=["Portfolio"])

# Personal Information Endpoints
@router.get("/personal", response_model=PersonalInfo)
async def get_personal_info():
    """Get personal information (public endpoint)."""
    personal = await DatabaseManager.get_personal_info()
    if not personal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Personal information not found"
        )
    return personal

@router.put("/personal", response_model=PersonalInfo)
async def update_personal_info(
    data: PersonalInfoCreate,
    current_user: dict = Depends(get_current_user)
):
    """Update personal information (admin only)."""
    try:
        updated_personal = await DatabaseManager.update_personal_info(data)
        return updated_personal
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error updating personal information"
        )

# Social Links Endpoints
@router.get("/social", response_model=SocialLinks)
async def get_social_links():
    """Get social links (public endpoint)."""
    social = await DatabaseManager.get_social_links()
    if not social:
        return SocialLinks()  # Return empty social links if none exist
    return social

@router.put("/social", response_model=SocialLinks)
async def update_social_links(
    data: SocialLinksCreate,
    current_user: dict = Depends(get_current_user)
):
    """Update social links (admin only)."""
    try:
        updated_social = await DatabaseManager.update_social_links(data)
        return updated_social
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error updating social links"
        )

# Skills Endpoints
@router.get("/skills", response_model=List[Skill])
async def get_skills():
    """Get all skills (public endpoint)."""
    return await DatabaseManager.get_all_skills()

@router.post("/skills", response_model=Skill)
async def create_skill(
    data: SkillCreate,
    current_user: dict = Depends(get_current_user)
):
    """Create new skill (admin only)."""
    try:
        skill = await DatabaseManager.create_skill(data)
        return skill
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error creating skill"
        )

@router.put("/skills/{skill_id}", response_model=Skill)
async def update_skill(
    skill_id: str,
    data: SkillUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update skill (admin only)."""
    skill = await DatabaseManager.update_skill(skill_id, data)
    if not skill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Skill not found"
        )
    return skill

@router.delete("/skills/{skill_id}")
async def delete_skill(
    skill_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Delete skill (admin only)."""
    deleted = await DatabaseManager.delete_skill(skill_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Skill not found"
        )
    return {"message": "Skill deleted successfully"}

# Experience Endpoints
@router.get("/experience", response_model=List[Experience])
async def get_experience():
    """Get all experience (public endpoint)."""
    return await DatabaseManager.get_all_experience()

@router.post("/experience", response_model=Experience)
async def create_experience(
    data: ExperienceCreate,
    current_user: dict = Depends(get_current_user)
):
    """Create new experience (admin only)."""
    try:
        experience = await DatabaseManager.create_experience(data)
        return experience
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error creating experience"
        )

@router.put("/experience/{exp_id}", response_model=Experience)
async def update_experience(
    exp_id: str,
    data: ExperienceUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update experience (admin only)."""
    experience = await DatabaseManager.update_experience(exp_id, data)
    if not experience:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Experience not found"
        )
    return experience

@router.delete("/experience/{exp_id}")
async def delete_experience(
    exp_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Delete experience (admin only)."""
    deleted = await DatabaseManager.delete_experience(exp_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Experience not found"
        )
    return {"message": "Experience deleted successfully"}

# Projects Endpoints
@router.get("/projects", response_model=List[Project])
async def get_projects():
    """Get all projects (public endpoint)."""
    return await DatabaseManager.get_all_projects()

@router.post("/projects", response_model=Project)
async def create_project(
    data: ProjectCreate,
    current_user: dict = Depends(get_current_user)
):
    """Create new project (admin only)."""
    try:
        project = await DatabaseManager.create_project(data)
        return project
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error creating project"
        )

@router.put("/projects/{project_id}", response_model=Project)
async def update_project(
    project_id: str,
    data: ProjectUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update project (admin only)."""
    project = await DatabaseManager.update_project(project_id, data)
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    return project

@router.delete("/projects/{project_id}")
async def delete_project(
    project_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Delete project (admin only)."""
    deleted = await DatabaseManager.delete_project(project_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    return {"message": "Project deleted successfully"}

# Messages Endpoints
@router.post("/messages", response_model=Message)
async def create_message(data: MessageCreate):
    """Submit contact form (public endpoint)."""
    try:
        message = await DatabaseManager.create_message(data)
        return message
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error submitting message"
        )

@router.get("/messages", response_model=List[Message])
async def get_messages(current_user: dict = Depends(get_current_user)):
    """Get all messages (admin only)."""
    return await DatabaseManager.get_all_messages()

@router.put("/messages/{message_id}/read", response_model=Message)
async def mark_message_read(
    message_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Mark message as read (admin only)."""
    message = await DatabaseManager.update_message(
        message_id, MessageUpdate(read=True)
    )
    if not message:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Message not found"
        )
    return message

@router.delete("/messages/{message_id}")
async def delete_message(
    message_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Delete message (admin only)."""
    deleted = await DatabaseManager.delete_message(message_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Message not found"
        )
    return {"message": "Message deleted successfully"}