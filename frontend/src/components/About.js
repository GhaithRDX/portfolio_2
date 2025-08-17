import React from 'react';
import { Code, Database, Server, Cloud, Users, Award } from 'lucide-react';
import { mockData } from '../mock';

const About = () => {
  const highlights = [
    { icon: <Code className="w-6 h-6" />, label: "Clean Code", value: "5+ Years" },
    { icon: <Database className="w-6 h-6" />, label: "Databases", value: "Expert" },
    { icon: <Server className="w-6 h-6" />, label: "Backend APIs", value: "100+" },
    { icon: <Cloud className="w-6 h-6" />, label: "Cloud Deploy", value: "AWS/Docker" },
    { icon: <Users className="w-6 h-6" />, label: "Team Projects", value: "50+" },
    { icon: <Award className="w-6 h-6" />, label: "Success Rate", value: "98%" }
  ];

  return (
    <section id="about" className="py-20 bg-white">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          {/* Section Header */}
          <div className="text-center mb-16">
            <h2 className="text-4xl lg:text-5xl font-bold text-gray-900 mb-4">
              About Me
            </h2>
            <div className="w-24 h-1 bg-blue-600 mx-auto mb-8"></div>
            <p className="text-xl text-gray-600 max-w-3xl mx-auto">
              Passionate about creating efficient, scalable backend solutions that power amazing user experiences.
            </p>
          </div>

          <div className="grid lg:grid-cols-2 gap-16 items-center">
            {/* Left Column - Image */}
            <div className="relative">
              <div className="relative z-10">
                <img 
                  src={mockData.personal.profileImage}
                  alt={mockData.personal.name}
                  className="w-full max-w-md mx-auto rounded-2xl shadow-2xl transform hover:scale-105 transition-all duration-300"
                />
              </div>
              {/* Decorative Elements */}
              <div className="absolute top-4 right-4 w-24 h-24 bg-blue-200 rounded-full opacity-50 animate-pulse"></div>
              <div className="absolute bottom-4 left-4 w-16 h-16 bg-blue-400 rounded-full opacity-30 animate-bounce"></div>
            </div>

            {/* Right Column - Content */}
            <div className="space-y-8">
              <div>
                <h3 className="text-2xl font-bold text-gray-900 mb-4">
                  Hi, I'm {mockData.personal.name}
                </h3>
                <p className="text-lg text-gray-600 leading-relaxed mb-6">
                  {mockData.personal.bio}
                </p>
                <p className="text-gray-600 leading-relaxed">
                  With over 5 years of experience in backend development, I specialize in building robust, 
                  scalable web applications using Django and Python. I'm passionate about writing clean, 
                  maintainable code and implementing best practices in software architecture.
                </p>
              </div>

              {/* Contact Info */}
              <div className="grid sm:grid-cols-2 gap-4">
                <div>
                  <p className="text-sm text-gray-500 mb-1">Email</p>
                  <p className="text-blue-600 font-medium">{mockData.personal.email}</p>
                </div>
                <div>
                  <p className="text-sm text-gray-500 mb-1">Phone</p>
                  <p className="text-gray-900 font-medium">{mockData.personal.phone}</p>
                </div>
                <div>
                  <p className="text-sm text-gray-500 mb-1">Location</p>
                  <p className="text-gray-900 font-medium">{mockData.personal.location}</p>
                </div>
                <div>
                  <p className="text-sm text-gray-500 mb-1">Website</p>
                  <p className="text-blue-600 font-medium">{mockData.social.website}</p>
                </div>
              </div>
            </div>
          </div>

          {/* Highlights Grid */}
          <div className="mt-20">
            <h3 className="text-2xl font-bold text-gray-900 text-center mb-12">
              Key Highlights
            </h3>
            <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-8">
              {highlights.map((highlight, index) => (
                <div 
                  key={index}
                  className="text-center group hover:scale-110 transition-all duration-300"
                >
                  <div className="w-16 h-16 bg-blue-100 rounded-full flex items-center justify-center mx-auto mb-4 text-blue-600 group-hover:bg-blue-600 group-hover:text-white transition-all duration-300">
                    {highlight.icon}
                  </div>
                  <p className="text-2xl font-bold text-gray-900 mb-1">{highlight.value}</p>
                  <p className="text-sm text-gray-600">{highlight.label}</p>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default About;