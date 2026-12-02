import React, { useState } from 'react';
import Navbar from './Navbar';
import Sidebar from './Sidebar';
import ProjectFooter from '../branding/ProjectFooter';

export default function PageLayout({ children }) {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  return (
    <div className="min-h-screen bg-white dark:bg-[#101114] text-[#1d1d1f] dark:text-[#f5f5f7] flex flex-col font-sans antialiased selection:bg-[#0071e3]/15 selection:text-[#0071e3] transition-colors duration-200">
      <a
        href="#main-content"
        className="sr-only focus:not-sr-only focus:fixed focus:top-3 focus:left-3 focus:z-[100] focus:px-4 focus:py-2 focus:rounded-full focus:bg-[#0071e3] focus:text-white focus:text-xs focus:font-semibold focus:shadow-lg"
      >
        Skip to main content
      </a>

      {/* Top Fixed Header */}
      <Navbar
        onOpenMobileMenu={() => setMobileMenuOpen(true)}
        isMobileMenuOpen={mobileMenuOpen}
      />

      {/* Slide-over Mobile Navigation Drawer */}
      <Sidebar isOpen={mobileMenuOpen} onClose={() => setMobileMenuOpen(false)} />

      {/* Main Content Viewport with Apple 52px top padding */}
      <main id="main-content" className="w-full pt-[52px] flex-1 flex flex-col bg-white dark:bg-[#101114] transition-colors duration-200">
        {children}
      </main>

      {/* Apple-grade Universal Footer */}
      <ProjectFooter />
    </div>
  );
}
