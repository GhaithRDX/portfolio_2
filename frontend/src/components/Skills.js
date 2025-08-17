import React, { useState, useEffect, useRef } from 'react';
import { mockData } from '../mock';

const Skills = () => {
  const [visibleSkills, setVisibleSkills] = useState([]);
  const skillsRef = useRef(null);

  const skillCategories = {
    'Backend': { color: 'bg-blue-600', lightColor: 'bg-blue-100' },
    'Programming': { color: 'bg-green-600', lightColor: 'bg-green-100' },
    'Database': { color: 'bg-purple-600', lightColor: 'bg-purple-100' },
    'DevOps': { color: 'bg-orange-600', lightColor: 'bg-orange-100' },
    'Cloud': { color: 'bg-indigo-600', lightColor: 'bg-indigo-100' },
    'Systems': { color: 'bg-red-600', lightColor: 'bg-red-100' },
    'Tools': { color: 'bg-yellow-600', lightColor: 'bg-yellow-100' }
  };

  useEffect(() => {
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          // Animate skills one by one
          mockData.skills.forEach((_, index) => {
            setTimeout(() => {
              setVisibleSkills(prev => [...prev, index]);
            }, index * 200);
          });
        }
      },
      { threshold: 0.3 }
    );

    if (skillsRef.current) {
      observer.observe(skillsRef.current);
    }

    return () => observer.disconnect();
  }, []);

  const groupedSkills = mockData.skills.reduce((acc, skill) => {
    if (!acc[skill.category]) {
      acc[skill.category] = [];
    }
    acc[skill.category].push(skill);
    return acc;
  }, {});

  return (
    <section id="skills" className="py-20 bg-gray-50">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          {/* Section Header */}
          <div className="text-center mb-16">
            <h2 className="text-4xl lg:text-5xl font-bold text-gray-900 mb-4">
              Technical Skills
            </h2>
            <div className="w-24 h-1 bg-blue-600 mx-auto mb-8"></div>
            <p className="text-xl text-gray-600 max-w-3xl mx-auto">
              Technologies and tools I use to bring ideas to life
            </p>
          </div>

          <div ref={skillsRef}>
            {/* Skills Grid by Category */}
            <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
              {Object.entries(groupedSkills).map(([category, skills]) => (
                <div 
                  key={category}
                  className="bg-white rounded-xl p-6 shadow-lg hover:shadow-xl transition-all duration-300 transform hover:scale-105"
                >
                  <div className="flex items-center mb-6">
                    <div className={`w-4 h-4 rounded-full ${skillCategories[category]?.color} mr-3`}></div>
                    <h3 className="text-xl font-bold text-gray-900">{category}</h3>
                  </div>
                  
                  <div className="space-y-4">
                    {skills.map((skill, skillIndex) => {
                      const globalIndex = mockData.skills.findIndex(s => s.name === skill.name);
                      const isVisible = visibleSkills.includes(globalIndex);
                      
                      return (
                        <div key={skill.name} className="space-y-2">
                          <div className="flex justify-between items-center">
                            <span className="text-gray-700 font-medium">{skill.name}</span>
                            <span className="text-sm text-gray-500">{skill.level}%</span>
                          </div>
                          <div className={`h-2 rounded-full ${skillCategories[category]?.lightColor}`}>
                            <div 
                              className={`h-full rounded-full ${skillCategories[category]?.color} transition-all duration-1000 ease-out`}
                              style={{ 
                                width: isVisible ? `${skill.level}%` : '0%',
                                transitionDelay: `${globalIndex * 200}ms`
                              }}
                            ></div>
                          </div>
                        </div>
                      );
                    })}
                  </div>
                </div>
              ))}
            </div>

            {/* Top Skills Showcase */}
            <div className="mt-16">
              <h3 className="text-2xl font-bold text-gray-900 text-center mb-12">
                Core Expertise
              </h3>
              <div className="grid grid-cols-2 md:grid-cols-5 gap-6">
                {mockData.skills
                  .filter(skill => skill.level >= 85)
                  .map((skill, index) => {
                    const isVisible = visibleSkills.includes(mockData.skills.findIndex(s => s.name === skill.name));
                    return (
                      <div 
                        key={skill.name}
                        className={`text-center transform transition-all duration-500 ${
                          isVisible ? 'translate-y-0 opacity-100' : 'translate-y-8 opacity-0'
                        }`}
                        style={{ transitionDelay: `${index * 100}ms` }}
                      >
                        <div className="relative w-20 h-20 mx-auto mb-4">
                          <div className="w-full h-full rounded-full bg-gray-200"></div>
                          <div 
                            className="absolute inset-0 rounded-full bg-gradient-to-t from-blue-600 to-blue-400 transition-all duration-1000"
                            style={{ 
                              clipPath: isVisible 
                                ? `polygon(0 ${100 - skill.level}%, 100% ${100 - skill.level}%, 100% 100%, 0% 100%)` 
                                : 'polygon(0 100%, 100% 100%, 100% 100%, 0% 100%)'
                            }}
                          ></div>
                          <div className="absolute inset-0 flex items-center justify-center text-white font-bold text-sm">
                            {skill.level}%
                          </div>
                        </div>
                        <p className="text-gray-900 font-medium">{skill.name}</p>
                      </div>
                    );
                  })}
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default Skills;