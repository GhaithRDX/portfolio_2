from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime
from typing import Optional, List
import os
from models import *
from auth import get_password_hash

from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime
from typing import Optional, List
import os
from pathlib import Path
from dotenv import load_dotenv
from models import *
from auth import get_password_hash

# Load environment variables
ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ.get('MONGO_URL')
if not mongo_url:
    raise ValueError("MONGO_URL environment variable is required")

client = AsyncIOMotorClient(mongo_url)
db = client[os.environ.get('DB_NAME', 'portfolio_db')]

# Collections
personal_collection = db.personal_info
social_collection = db.social_links
skills_collection = db.skills
experience_collection = db.experience
projects_collection = db.projects
messages_collection = db.messages
admin_collection = db.admin_users

class DatabaseManager:
    # Personal Info operations
    @staticmethod
    async def get_personal_info() -> Optional[PersonalInfo]:
        """Get personal information."""
        doc = await personal_collection.find_one()
        if doc:
            doc.pop('_id', None)
            return PersonalInfo(**doc)
        return None

    @staticmethod
    async def update_personal_info(data: PersonalInfoCreate) -> PersonalInfo:
        """Update or create personal information."""
        personal_dict = data.dict()
        await personal_collection.replace_one(
            {}, personal_dict, upsert=True
        )
        return PersonalInfo(**personal_dict)

    # Social Links operations
    @staticmethod
    async def get_social_links() -> Optional[SocialLinks]:
        """Get social links."""
        doc = await social_collection.find_one()
        if doc:
            doc.pop('_id', None)
            return SocialLinks(**doc)
        return None

    @staticmethod
    async def update_social_links(data: SocialLinksCreate) -> SocialLinks:
        """Update or create social links."""
        social_dict = data.dict()
        await social_collection.replace_one(
            {}, social_dict, upsert=True
        )
        return SocialLinks(**social_dict)

    # Skills operations
    @staticmethod
    async def get_all_skills() -> List[Skill]:
        """Get all skills."""
        skills = []
        async for doc in skills_collection.find():
            doc.pop('_id', None)
            skills.append(Skill(**doc))
        return skills

    @staticmethod
    async def create_skill(data: SkillCreate) -> Skill:
        """Create a new skill."""
        skill = Skill(**data.dict())
        await skills_collection.insert_one(skill.dict())
        return skill

    @staticmethod
    async def update_skill(skill_id: str, data: SkillUpdate) -> Optional[Skill]:
        """Update a skill."""
        update_data = {k: v for k, v in data.dict().items() if v is not None}
        result = await skills_collection.update_one(
            {"id": skill_id}, {"$set": update_data}
        )
        if result.matched_count:
            doc = await skills_collection.find_one({"id": skill_id})
            if doc:
                doc.pop('_id', None)
                return Skill(**doc)
        return None

    @staticmethod
    async def delete_skill(skill_id: str) -> bool:
        """Delete a skill."""
        result = await skills_collection.delete_one({"id": skill_id})
        return result.deleted_count > 0

    # Experience operations
    @staticmethod
    async def get_all_experience() -> List[Experience]:
        """Get all experience."""
        experiences = []
        async for doc in experience_collection.find():
            doc.pop('_id', None)
            experiences.append(Experience(**doc))
        return experiences

    @staticmethod
    async def create_experience(data: ExperienceCreate) -> Experience:
        """Create new experience."""
        experience = Experience(**data.dict())
        await experience_collection.insert_one(experience.dict())
        return experience

    @staticmethod
    async def update_experience(exp_id: str, data: ExperienceUpdate) -> Optional[Experience]:
        """Update experience."""
        update_data = {k: v for k, v in data.dict().items() if v is not None}
        result = await experience_collection.update_one(
            {"id": exp_id}, {"$set": update_data}
        )
        if result.matched_count:
            doc = await experience_collection.find_one({"id": exp_id})
            if doc:
                doc.pop('_id', None)
                return Experience(**doc)
        return None

    @staticmethod
    async def delete_experience(exp_id: str) -> bool:
        """Delete experience."""
        result = await experience_collection.delete_one({"id": exp_id})
        return result.deleted_count > 0

    # Projects operations
    @staticmethod
    async def get_all_projects() -> List[Project]:
        """Get all projects."""
        projects = []
        async for doc in projects_collection.find().sort("created_at", -1):
            doc.pop('_id', None)
            projects.append(Project(**doc))
        return projects

    @staticmethod
    async def create_project(data: ProjectCreate) -> Project:
        """Create new project."""
        project = Project(**data.dict())
        await projects_collection.insert_one(project.dict())
        return project

    @staticmethod
    async def update_project(project_id: str, data: ProjectUpdate) -> Optional[Project]:
        """Update project."""
        update_data = {k: v for k, v in data.dict().items() if v is not None}
        result = await projects_collection.update_one(
            {"id": project_id}, {"$set": update_data}
        )
        if result.matched_count:
            doc = await projects_collection.find_one({"id": project_id})
            if doc:
                doc.pop('_id', None)
                return Project(**doc)
        return None

    @staticmethod
    async def delete_project(project_id: str) -> bool:
        """Delete project."""
        result = await projects_collection.delete_one({"id": project_id})
        return result.deleted_count > 0

    # Messages operations
    @staticmethod
    async def get_all_messages() -> List[Message]:
        """Get all messages."""
        messages = []
        async for doc in messages_collection.find().sort("timestamp", -1):
            doc.pop('_id', None)
            messages.append(Message(**doc))
        return messages

    @staticmethod
    async def create_message(data: MessageCreate) -> Message:
        """Create new message."""
        message = Message(**data.dict())
        await messages_collection.insert_one(message.dict())
        return message

    @staticmethod
    async def update_message(message_id: str, data: MessageUpdate) -> Optional[Message]:
        """Update message."""
        update_data = {k: v for k, v in data.dict().items() if v is not None}
        result = await messages_collection.update_one(
            {"id": message_id}, {"$set": update_data}
        )
        if result.matched_count:
            doc = await messages_collection.find_one({"id": message_id})
            if doc:
                doc.pop('_id', None)
                return Message(**doc)
        return None

    @staticmethod
    async def delete_message(message_id: str) -> bool:
        """Delete message."""
        result = await messages_collection.delete_one({"id": message_id})
        return result.deleted_count > 0

    # Admin operations
    @staticmethod
    async def get_admin_user(username: str) -> Optional[AdminUser]:
        """Get admin user by username."""
        doc = await admin_collection.find_one({"username": username})
        if doc:
            doc.pop('_id', None)
            return AdminUser(**doc)
        return None

    @staticmethod
    async def create_admin_user(data: AdminUserCreate) -> AdminUser:
        """Create admin user."""
        admin = AdminUser(
            username=data.username,
            password_hash=get_password_hash(data.password)
        )
        await admin_collection.insert_one(admin.dict())
        return admin

    @staticmethod
    async def update_admin_credentials(username: str, data: AdminUpdate) -> Optional[AdminUser]:
        """Update admin credentials."""
        update_data = {}
        if data.username:
            update_data["username"] = data.username
        if data.password:
            update_data["password_hash"] = get_password_hash(data.password)
        
        if update_data:
            result = await admin_collection.update_one(
                {"username": username}, {"$set": update_data}
            )
            if result.matched_count:
                new_username = data.username if data.username else username
                doc = await admin_collection.find_one({"username": new_username})
                if doc:
                    doc.pop('_id', None)
                    return AdminUser(**doc)
        return None

# Initialize database with default data
async def init_database():
    """Initialize database with default data."""
    from auth import get_password_hash
    
    # Check if admin user exists, if not create default
    admin_exists = await admin_collection.find_one({"username": "Ghaith"})
    if not admin_exists:
        default_admin = AdminUser(
            username="Ghaith",
            password_hash=get_password_hash("Ghaith")
        )
        await admin_collection.insert_one(default_admin.dict())
        print("✅ Default admin user created")

    # Initialize with default personal info if none exists
    personal_exists = await personal_collection.find_one()
    if not personal_exists:
        default_personal = {
            "name": "Ghaith",
            "title": "Backend Django Developer",
            "bio": "Passionate IT Engineer with expertise in Django development, creating robust and scalable web solutions. I love turning complex problems into simple, elegant code.",
            "profile_image": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&h=400&fit=crop&crop=face",
            "email": "ghaith@example.com",
            "phone": "+1 (555) 123-4567",
            "location": "San Francisco, CA",
            "cv_url": "/assets/Ghaith_CV.pdf"
        }
        await personal_collection.insert_one(default_personal)
        print("✅ Default personal info created")

    # Initialize social links if none exist
    social_exists = await social_collection.find_one()
    if not social_exists:
        default_social = {
            "github": "https://github.com/ghaith",
            "linkedin": "https://linkedin.com/in/ghaith",
            "twitter": "https://twitter.com/ghaith",
            "website": "https://ghaith.dev"
        }
        await social_collection.insert_one(default_social)
        print("✅ Default social links created")