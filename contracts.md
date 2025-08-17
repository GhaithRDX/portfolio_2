# Portfolio Backend Integration Contracts

## Overview
This document outlines the API contracts and data models needed to integrate the frontend portfolio with a Django/FastAPI backend.

## Current Mock Data Structure

### 1. Personal Information
**Frontend Mock Location**: `mock.js -> mockData.personal`
**Backend Model**: `PersonalInfo`

```python
class PersonalInfo(BaseModel):
    name: str
    title: str
    bio: str
    profile_image: Optional[str]
    email: str
    phone: str
    location: str
    cv_url: Optional[str]
```

### 2. Social Links
**Frontend Mock Location**: `mock.js -> mockData.social`
**Backend Model**: `SocialLinks`

```python
class SocialLinks(BaseModel):
    github: Optional[str]
    linkedin: Optional[str]
    twitter: Optional[str]
    website: Optional[str]
```

### 3. Skills
**Frontend Mock Location**: `mock.js -> mockData.skills`
**Backend Model**: `Skill`

```python
class Skill(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    level: int  # 1-100
    category: str  # Backend, Programming, Database, etc.
```

### 4. Experience
**Frontend Mock Location**: `mock.js -> mockData.experience`
**Backend Model**: `Experience`

```python
class Experience(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    company: str
    position: str
    duration: str
    description: str
    technologies: List[str]
```

### 5. Projects
**Frontend Mock Location**: `mock.js -> mockData.projects`
**Backend Model**: `Project`

```python
class Project(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    description: str
    image: str  # URL or file path
    technologies: List[str]
    github_link: str
    demo_link: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
```

### 6. Messages (Contact Form)
**Frontend Mock Location**: `mock.js -> mockData.messages`
**Backend Model**: `Message`

```python
class Message(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: str
    subject: str
    message: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    read: bool = False
```

### 7. Admin Credentials
**Frontend Mock Location**: `mock.js -> mockData.admin`
**Backend Model**: `AdminUser`

```python
class AdminUser(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    username: str
    password_hash: str  # Hashed password
    created_at: datetime = Field(default_factory=datetime.utcnow)
```

## Required API Endpoints

### Authentication Endpoints
- `POST /api/auth/login` - Admin login
- `POST /api/auth/logout` - Admin logout
- `GET /api/auth/verify` - Verify token

### Personal Information Endpoints
- `GET /api/personal` - Get personal info (public)
- `PUT /api/personal` - Update personal info (admin only)
- `GET /api/social` - Get social links (public)
- `PUT /api/social` - Update social links (admin only)

### Skills Endpoints
- `GET /api/skills` - Get all skills (public)
- `POST /api/skills` - Create skill (admin only)
- `PUT /api/skills/{skill_id}` - Update skill (admin only)
- `DELETE /api/skills/{skill_id}` - Delete skill (admin only)

### Experience Endpoints
- `GET /api/experience` - Get all experience (public)
- `POST /api/experience` - Create experience (admin only)
- `PUT /api/experience/{exp_id}` - Update experience (admin only)
- `DELETE /api/experience/{exp_id}` - Delete experience (admin only)

### Projects Endpoints
- `GET /api/projects` - Get all projects (public)
- `POST /api/projects` - Create project (admin only)
- `PUT /api/projects/{project_id}` - Update project (admin only)
- `DELETE /api/projects/{project_id}` - Delete project (admin only)

### Messages Endpoints
- `POST /api/messages` - Submit contact form (public)
- `GET /api/messages` - Get all messages (admin only)
- `PUT /api/messages/{message_id}/read` - Mark message as read (admin only)
- `DELETE /api/messages/{message_id}` - Delete message (admin only)

### File Upload Endpoints
- `POST /api/upload/image` - Upload profile/project images (admin only)
- `POST /api/upload/cv` - Upload CV file (admin only)

### Admin Settings Endpoints
- `PUT /api/admin/credentials` - Update admin credentials (admin only)

## Frontend Integration Points

### Components Using Backend Data:
1. **Hero.js** - `mockData.personal` → `/api/personal`
2. **About.js** - `mockData.personal` → `/api/personal`
3. **Skills.js** - `mockData.skills` → `/api/skills`
4. **Experience.js** - `mockData.experience` → `/api/experience`
5. **Projects.js** - `mockData.projects` → `/api/projects`
6. **Contact.js** - `mockAPI.addMessage()` → `POST /api/messages`
7. **AdminLogin.js** - `mockAPI.login()` → `POST /api/auth/login`
8. **AdminPanel.js** - All mock CRUD operations → Real API endpoints
9. **Messages.js** - `mockData.messages` → `/api/messages`

### Mock API Functions to Replace:
- `mockAPI.updatePersonalInfo()` → API call to `/api/personal`
- `mockAPI.addProject()` → API call to `POST /api/projects`
- `mockAPI.updateProject()` → API call to `PUT /api/projects/{id}`
- `mockAPI.deleteProject()` → API call to `DELETE /api/projects/{id}`
- `mockAPI.addMessage()` → API call to `POST /api/messages`
- `mockAPI.markMessageRead()` → API call to `PUT /api/messages/{id}/read`
- `mockAPI.login()` → API call to `POST /api/auth/login`

## Authentication Strategy
- JWT tokens for admin authentication
- Tokens stored in localStorage with proper expiration
- Protected routes with token verification
- Login/logout functionality

## Database Collections/Tables Needed:
1. `personal_info` - Single document/row for personal information
2. `social_links` - Single document/row for social links
3. `skills` - Multiple documents for each skill
4. `experience` - Multiple documents for each job
5. `projects` - Multiple documents for each project
6. `messages` - Multiple documents for contact form submissions
7. `admin_users` - Admin authentication credentials
8. `files` - Optional: Track uploaded files

## Environment Variables Needed:
- `JWT_SECRET_KEY` - For JWT token signing
- `UPLOAD_DIR` - Directory for file uploads
- `MAX_FILE_SIZE` - Maximum file upload size

## File Upload Considerations:
- CV files: PDF format, max 5MB
- Profile images: JPG/PNG format, max 2MB
- Project images: JPG/PNG format, max 2MB
- Store files in `/static/uploads/` directory

## Initial Data Migration:
After backend implementation, need to migrate mock data to database:
1. Create initial admin user (username: Ghaith, password: hashed Ghaith)
2. Insert mock personal information
3. Insert mock social links
4. Insert mock skills data
5. Insert mock experience data
6. Insert mock projects data

## Frontend Changes Required:
1. Replace all `mockData` imports with API calls
2. Add loading states for all data fetching
3. Add error handling for API failures
4. Update `AuthContext` to use real authentication
5. Add proper form validation and submission handling
6. Remove `mock.js` file after migration

## Testing Requirements:
1. Test all CRUD operations for each model
2. Test authentication flow (login/logout)
3. Test file upload functionality
4. Test contact form submission
5. Test admin panel functionality
6. Test public portfolio display