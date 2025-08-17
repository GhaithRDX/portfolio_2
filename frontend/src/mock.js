// Mock data for portfolio website
export const mockData = {
  // Personal Information
  personal: {
    name: "Ghaith",
    title: "Backend Django Developer",
    bio: "Passionate IT Engineer with expertise in Django development, creating robust and scalable web solutions. I love turning complex problems into simple, elegant code.",
    profileImage: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&h=400&fit=crop&crop=face",
    email: "ghaith@example.com",
    phone: "+1 (555) 123-4567",
    location: "San Francisco, CA",
    cvUrl: "/assets/Ghaith_CV.pdf"
  },

  // Social Links
  social: {
    github: "https://github.com/ghaith",
    linkedin: "https://linkedin.com/in/ghaith",
    twitter: "https://twitter.com/ghaith",
    website: "https://ghaith.dev"
  },

  // Skills
  skills: [
    { name: "Django", level: 95, category: "Backend" },
    { name: "Python", level: 90, category: "Programming" },
    { name: "PostgreSQL", level: 85, category: "Database" },
    { name: "REST API", level: 90, category: "Backend" },
    { name: "Docker", level: 80, category: "DevOps" },
    { name: "Redis", level: 75, category: "Database" },
    { name: "AWS", level: 70, category: "Cloud" },
    { name: "Git", level: 90, category: "Tools" },
    { name: "JavaScript", level: 75, category: "Programming" },
    { name: "Linux", level: 85, category: "Systems" }
  ],

  // Experience
  experience: [
    {
      id: 1,
      company: "TechCorp Solutions",
      position: "Senior Django Developer",
      duration: "Jan 2022 - Present",
      description: "Lead backend development for enterprise applications serving 100K+ users. Architected microservices using Django and implemented CI/CD pipelines.",
      technologies: ["Django", "Python", "PostgreSQL", "Redis", "AWS"]
    },
    {
      id: 2,
      company: "StartupHub Inc",
      position: "Django Developer",
      duration: "Jun 2020 - Dec 2021",
      description: "Developed and maintained multiple Django applications. Built RESTful APIs and integrated third-party services for fintech solutions.",
      technologies: ["Django", "Python", "MySQL", "Docker", "Celery"]
    },
    {
      id: 3,
      company: "DevAgency",
      position: "Junior Backend Developer",
      duration: "Aug 2019 - May 2020",
      description: "Started career building web applications with Django. Collaborated with frontend teams and learned best practices in software development.",
      technologies: ["Django", "Python", "SQLite", "Git", "HTML/CSS"]
    }
  ],

  // Projects
  projects: [
    {
      id: 1,
      title: "E-Commerce Platform",
      description: "Full-featured e-commerce platform with payment integration, inventory management, and admin dashboard. Built for scalability with 50K+ products.",
      image: "https://images.unsplash.com/photo-1563013544-824ae1b704d3?w=600&h=400&fit=crop",
      technologies: ["Django", "Python", "PostgreSQL", "Redis", "Stripe API"],
      githubLink: "https://github.com/ghaith/ecommerce-platform",
      demoLink: "https://ecommerce-demo.ghaith.dev"
    },
    {
      id: 2,
      title: "Task Management API",
      description: "RESTful API for task management with user authentication, real-time notifications, and team collaboration features.",
      image: "https://images.unsplash.com/photo-1611224923853-80b023f02d71?w=600&h=400&fit=crop",
      technologies: ["Django REST", "Python", "WebSocket", "JWT", "Docker"],
      githubLink: "https://github.com/ghaith/task-api",
      demoLink: "https://taskapi.ghaith.dev"
    },
    {
      id: 3,
      title: "Analytics Dashboard",
      description: "Real-time analytics dashboard for business intelligence with data visualization and automated reporting features.",
      image: "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=600&h=400&fit=crop",
      technologies: ["Django", "Python", "Chart.js", "Celery", "PostgreSQL"],
      githubLink: "https://github.com/ghaith/analytics-dashboard",
      demoLink: "https://analytics.ghaith.dev"
    }
  ],

  // Messages (for admin panel)
  messages: [
    {
      id: 1,
      name: "John Doe",
      email: "john@example.com",
      subject: "Project Collaboration",
      message: "Hi Ghaith, I'm interested in collaborating on a Django project. Would love to discuss further.",
      timestamp: "2024-01-15T10:30:00Z",
      read: false
    },
    {
      id: 2,
      name: "Sarah Smith",
      email: "sarah@techcorp.com",
      subject: "Job Opportunity",
      message: "We have an exciting Django developer position that might interest you. Please let me know if you'd like to hear more.",
      timestamp: "2024-01-14T14:22:00Z",
      read: true
    }
  ],

  // Admin credentials
  admin: {
    username: "Ghaith",
    password: "Ghaith"
  }
};

// Helper functions for mock data manipulation
export const mockAPI = {
  // Personal info
  updatePersonalInfo: (data) => {
    mockData.personal = { ...mockData.personal, ...data };
    return Promise.resolve(mockData.personal);
  },

  // Projects
  addProject: (project) => {
    const newProject = { ...project, id: Date.now() };
    mockData.projects.push(newProject);
    return Promise.resolve(newProject);
  },

  updateProject: (id, data) => {
    const index = mockData.projects.findIndex(p => p.id === id);
    if (index !== -1) {
      mockData.projects[index] = { ...mockData.projects[index], ...data };
      return Promise.resolve(mockData.projects[index]);
    }
    return Promise.reject(new Error('Project not found'));
  },

  deleteProject: (id) => {
    mockData.projects = mockData.projects.filter(p => p.id !== id);
    return Promise.resolve(true);
  },

  // Messages
  addMessage: (message) => {
    const newMessage = {
      ...message,
      id: Date.now(),
      timestamp: new Date().toISOString(),
      read: false
    };
    mockData.messages.unshift(newMessage);
    return Promise.resolve(newMessage);
  },

  markMessageRead: (id) => {
    const message = mockData.messages.find(m => m.id === id);
    if (message) {
      message.read = true;
      return Promise.resolve(message);
    }
    return Promise.reject(new Error('Message not found'));
  },

  // Skills
  updateSkills: (skills) => {
    mockData.skills = skills;
    return Promise.resolve(skills);
  },

  // Experience
  updateExperience: (experience) => {
    mockData.experience = experience;
    return Promise.resolve(experience);
  },

  // Auth
  login: (username, password) => {
    if (username === mockData.admin.username && password === mockData.admin.password) {
      return Promise.resolve({ success: true, token: 'mock-jwt-token' });
    }
    return Promise.resolve({ success: false, message: 'Invalid credentials' });
  },

  updateCredentials: (username, password) => {
    mockData.admin.username = username;
    mockData.admin.password = password;
    return Promise.resolve(true);
  }
};