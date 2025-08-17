import React, { useState, useEffect } from 'react';
import { ChevronDown, Github, Linkedin, Mail, MapPin } from 'lucide-react';
import { mockData } from '../mock';

const Hero = () => {
  const [displayedText, setDisplayedText] = useState('');
  const [currentIndex, setCurrentIndex] = useState(0);
  const fullText = "Backend Django Developer";

  useEffect(() => {
    if (currentIndex < fullText.length) {
      const timeout = setTimeout(() => {
        setDisplayedText(prev => prev + fullText[currentIndex]);
        setCurrentIndex(prev => prev + 1);
      }, 100);
      return () => clearTimeout(timeout);
    }
  }, [currentIndex, fullText]);

  const scrollToAbout = () => {
    document.getElementById('about')?.scrollIntoView({ behavior: 'smooth' });
  };

  return (
    <section id="hero" className="min-h-screen flex items-center justify-center relative bg-gradient-to-br from-blue-50 to-white overflow-hidden">
      {/* Background Animation */}
      <div className="absolute inset-0 opacity-10">
        <div className="absolute top-20 left-10 w-20 h-20 bg-blue-600 rounded-full animate-pulse"></div>
        <div className="absolute top-40 right-20 w-16 h-16 bg-blue-400 rounded-full animate-bounce delay-300"></div>
        <div className="absolute bottom-40 left-1/4 w-12 h-12 bg-blue-500 rounded-full animate-ping delay-700"></div>
        <div className="absolute bottom-20 right-1/3 w-8 h-8 bg-blue-300 rounded-full animate-pulse delay-1000"></div>
      </div>

      <div className="container mx-auto px-4 sm:px-6 lg:px-8 text-center relative z-10">
        <div className="max-w-4xl mx-auto">
          {/* Profile Image */}
          <div className="mb-8 flex justify-center">
            <div className="relative">
              <div className="w-32 h-32 lg:w-40 lg:h-40 rounded-full overflow-hidden border-4 border-white shadow-2xl transform hover:scale-110 transition-all duration-300">
                <img 
                  src={mockData.personal.profileImage} 
                  alt={mockData.personal.name}
                  className="w-full h-full object-cover"
                />
              </div>
              <div className="absolute -bottom-2 -right-2 w-8 h-8 bg-green-500 rounded-full border-4 border-white animate-pulse"></div>
            </div>
          </div>

          {/* Greeting */}
          <div className="mb-4 opacity-0 animate-fade-in-up" style={{ animationDelay: '0.2s' }}>
            <span className="inline-block px-4 py-2 bg-blue-600 text-white rounded-full text-sm font-medium tracking-wide">
              👋 Hello, I'm
            </span>
          </div>

          {/* Name */}
          <h1 className="text-4xl sm:text-5xl lg:text-7xl font-bold text-gray-900 mb-6 opacity-0 animate-fade-in-up" style={{ animationDelay: '0.4s' }}>
            {mockData.personal.name}
          </h1>

          {/* Animated Title */}
          <div className="text-xl sm:text-2xl lg:text-3xl text-blue-600 font-medium mb-8 h-12 opacity-0 animate-fade-in-up" style={{ animationDelay: '0.6s' }}>
            <span>{displayedText}</span>
            <span className="animate-blink">|</span>
          </div>

          {/* Bio */}
          <p className="text-lg text-gray-600 max-w-2xl mx-auto mb-12 leading-relaxed opacity-0 animate-fade-in-up" style={{ animationDelay: '0.8s' }}>
            {mockData.personal.bio}
          </p>

          {/* Contact Info & Social Links */}
          <div className="flex flex-col sm:flex-row items-center justify-center space-y-4 sm:space-y-0 sm:space-x-8 mb-12 opacity-0 animate-fade-in-up" style={{ animationDelay: '1s' }}>
            <div className="flex items-center space-x-2 text-gray-600">
              <MapPin size={18} />
              <span>{mockData.personal.location}</span>
            </div>
            
            <div className="flex items-center space-x-4">
              <a 
                href={`mailto:${mockData.personal.email}`}
                className="p-3 bg-white rounded-full shadow-lg hover:shadow-xl transform hover:scale-110 transition-all duration-300 text-blue-600 hover:bg-blue-600 hover:text-white"
              >
                <Mail size={20} />
              </a>
              <a 
                href={mockData.social.github}
                target="_blank"
                rel="noopener noreferrer"
                className="p-3 bg-white rounded-full shadow-lg hover:shadow-xl transform hover:scale-110 transition-all duration-300 text-gray-700 hover:bg-gray-900 hover:text-white"
              >
                <Github size={20} />
              </a>
              <a 
                href={mockData.social.linkedin}
                target="_blank"
                rel="noopener noreferrer"
                className="p-3 bg-white rounded-full shadow-lg hover:shadow-xl transform hover:scale-110 transition-all duration-300 text-blue-700 hover:bg-blue-700 hover:text-white"
              >
                <Linkedin size={20} />
              </a>
            </div>
          </div>

          {/* CTA Buttons */}
          <div className="flex flex-col sm:flex-row items-center justify-center space-y-4 sm:space-y-0 sm:space-x-6 mb-16 opacity-0 animate-fade-in-up" style={{ animationDelay: '1.2s' }}>
            <button 
              onClick={() => document.getElementById('contact')?.scrollIntoView({ behavior: 'smooth' })}
              className="bg-blue-600 text-white px-8 py-4 rounded-full font-medium hover:bg-blue-700 transform hover:scale-105 transition-all duration-300 shadow-lg hover:shadow-xl"
            >
              Let's Work Together
            </button>
            <button 
              onClick={() => document.getElementById('projects')?.scrollIntoView({ behavior: 'smooth' })}
              className="border-2 border-blue-600 text-blue-600 px-8 py-4 rounded-full font-medium hover:bg-blue-600 hover:text-white transform hover:scale-105 transition-all duration-300"
            >
              View My Work
            </button>
          </div>

          {/* Scroll Indicator */}
          <button 
            onClick={scrollToAbout}
            className="text-gray-400 hover:text-blue-600 transition-colors duration-300 animate-bounce opacity-0 animate-fade-in-up" 
            style={{ animationDelay: '1.4s' }}
          >
            <ChevronDown size={32} />
          </button>
        </div>
      </div>

      {/* Custom Styles */}
      <style jsx>{`
        @keyframes fade-in-up {
          from {
            opacity: 0;
            transform: translateY(30px);
          }
          to {
            opacity: 1;
            transform: translateY(0);
          }
        }
        
        @keyframes blink {
          0%, 50% { opacity: 1; }
          51%, 100% { opacity: 0; }
        }
        
        .animate-fade-in-up {
          animation: fade-in-up 0.6s ease-out forwards;
        }
        
        .animate-blink {
          animation: blink 1s infinite;
        }
      `}</style>
    </section>
  );
};

export default Hero;