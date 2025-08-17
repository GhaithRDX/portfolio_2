from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import uuid

# Personal Information Models
class PersonalInfo(BaseModel):
    name: str
    title: str
    bio: str
    profile_image: Optional[str] = None
    email: str
    phone: str
    location: str
    cv_url: Optional[str] = None

class PersonalInfoCreate(BaseModel):
    name: str
    title: str
    bio: str
    profile_image: Optional[str] = None
    email: str
    phone: str
    location: str
    cv_url: Optional[str] = None

# Social Links Models
class SocialLinks(BaseModel):
    github: Optional[str] = None
    linkedin: Optional[str] = None
    twitter: Optional[str] = None
    website: Optional[str] = None

class SocialLinksCreate(BaseModel):
    github: Optional[str] = None
    linkedin: Optional[str] = None
    twitter: Optional[str] = None
    website: Optional[str] = None

# Skills Models
class Skill(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    level: int  # 1-100
    category: str

class SkillCreate(BaseModel):
    name: str
    level: int
    category: str

class SkillUpdate(BaseModel):
    name: Optional[str] = None
    level: Optional[int] = None
    category: Optional[str] = None

# Experience Models
class Experience(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    company: str
    position: str
    duration: str
    description: str
    technologies: List[str]

class ExperienceCreate(BaseModel):
    company: str
    position: str
    duration: str
    description: str
    technologies: List[str]

class ExperienceUpdate(BaseModel):
    company: Optional[str] = None
    position: Optional[str] = None
    duration: Optional[str] = None
    description: Optional[str] = None
    technologies: Optional[List[str]] = None

# Projects Models
class Project(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    description: str
    image: str
    technologies: List[str]
    github_link: str
    demo_link: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ProjectCreate(BaseModel):
    title: str
    description: str
    image: str
    technologies: List[str]
    github_link: str
    demo_link: str

class ProjectUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    image: Optional[str] = None
    technologies: Optional[List[str]] = None
    github_link: Optional[str] = None
    demo_link: Optional[str] = None

# Messages Models
class Message(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: str
    subject: str
    message: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    read: bool = False

class MessageCreate(BaseModel):
    name: str
    email: str
    subject: str
    message: str

class MessageUpdate(BaseModel):
    read: Optional[bool] = None

# Authentication Models
class AdminUser(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    username: str
    password_hash: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

class AdminUserCreate(BaseModel):
    username: str
    password: str

class AdminLogin(BaseModel):
    username: str
    password: str

class AdminUpdate(BaseModel):
    username: Optional[str] = None
    password: Optional[str] = None

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

# Response Models
class AuthResponse(BaseModel):
    success: bool
    message: str
    access_token: Optional[str] = None
    token_type: Optional[str] = None

class MessageResponse(BaseModel):
    success: bool
    message: str
    data: Optional[dict] = None