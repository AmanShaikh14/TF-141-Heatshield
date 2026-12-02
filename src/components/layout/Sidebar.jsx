import React, { useEffect } from 'react';
import { NavLink } from 'react-router-dom';
import IndianFlag from '../branding/IndianFlag';
import { useAuth } from '../../context/AuthContext';
import ThemeToggle from '../common/ThemeToggle';

export default function Sidebar({ isOpen, onClose }) {
  const { user } = useAuth();

  useEffect(() => {
    if (!isOpen) return undefined;
    const handleKeyDown = (event) => {
      if (event.key === 'Escape') {
        onClose();
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [isOpen, onClose]);

  const navItems = [
    { path: '/', label: 'Overview', icon: 'home' },
    { path: '/dashboard', label: 'Analytics Dashboard', icon: 'query_stats' },
    { path: '/heat-map', label: 'India Heat Map', icon: 'map' },
    { path: '/explore-data', label: 'Data Explorer', icon: 'dataset' },
    { path: '/methodology', label: 'Methodology & Science', icon: 'science' },
    { path: '/system-architecture', label: 'System Architecture', icon: 'account_tree' },
    { path: '/team', label: 'Team & Project', icon: 'groups' },
    { path: '/submit-reading', label: 'Submit Reading', icon: 'edit_calendar' },
    { path: '/contact', label: 'Contact & Inquiries', icon: 'mail' },
    {
      path: user ? '/profile' : '/login',
      label: user ? 'Researcher Profile' : 'Sign In / Register',
      icon: user ? 'account_circle' : 'login',
    },
  ];

  return (
    <div
      id="mobile-navigation-drawer"
      className={`mobile-drawer-overlay xl:hidden ${isOpen ? 'is-open' : ''}`}
      aria-hidden={!isOpen}
    >
      {/* Dimmed Backdrop */}
      <div
        className="fixed inset-0 bg-black/40 backdrop-blur-sm"
        onClick={onClose}
        aria-hidden="true"
      />

      {/* Frosted Glass Drawer Container */}
      <div
        role="dialog"
        aria-modal="true"
        aria-label="Mobile Navigation"
        className="mobile-drawer-panel fixed inset-y-0 right-0 max-w-xs w-full bg-white/95 dark:bg-[#161617]/95 backdrop-blur-2xl shadow-2xl flex flex-col justify-between border-l border-black/[0.06] dark:border-white/[0.08] p-5 sm:p-6 overflow-y-auto overscroll-contain"
      >
        <div className="flex flex-col space-y-5">
          {/* Header */}
          <div className="flex items-center justify-between pb-4 border-b border-black/[0.06] dark:border-white/[0.08]">
            <div className="flex items-center gap-2.5">
              <img
                src="/branding/heatshield-icon.svg"
                alt="HeatShield logo"
                className="h-6 w-auto object-contain"
              />
              <span className="font-semibold text-[16px] text-[#1d1d1f] dark:text-[#f5f5f7] tracking-tight">
                HeatShield
              </span>
            </div>
            <button
              type="button"
              onClick={onClose}
              className="navbar-control-focus w-9 h-9 rounded-full flex items-center justify-center bg-[#f5f5f7] dark:bg-[#22252b] border border-black/[0.06] dark:border-white/[0.08] text-[#6e6e73] dark:text-[#a5a9b4] hover:text-[#1d1d1f] dark:hover:text-[#f5f5f7] hover:bg-[#e8e8ed] dark:hover:bg-[#2e323b] active:scale-95 transition-all"
              aria-label="Close menu"
            >
              <span className="material-symbols-outlined text-[20px]" aria-hidden="true">close</span>
            </button>
          </div>

          {/* Theme Selector Segmented Pill */}
          <div className="flex flex-col gap-1.5">
            <span className="text-[10px] font-mono uppercase tracking-wider text-[#86868b] dark:text-[#a5a9b4]">Appearance</span>
            <ThemeToggle variant="segmented" className="w-full justify-between" />
          </div>

          {/* Academic Badge */}
          <div className="flex items-center gap-2 px-3 py-1.5 rounded-full bg-black/[0.03] dark:bg-white/[0.05] text-[#6e6e73] dark:text-[#a5a9b4] text-[11px] font-mono">
            <span className="w-1.5 h-1.5 rounded-full bg-[#059669] shrink-0"></span>
            <span className="uppercase tracking-wider">Simulation • 2021–2025</span>
          </div>

          {/* Navigation Links */}
          <nav className="flex flex-col space-y-1.5" aria-label="Mobile Navigation Links">
            {navItems.map((item) => (
              <NavLink
                key={item.path}
                to={item.path}
                end={item.path === '/'}
                onClick={onClose}
                className={({ isActive }) =>
                  `mobile-nav-link ${isActive ? 'mobile-nav-link--active' : ''}`
                }
              >
                <span className="material-symbols-outlined text-[20px] shrink-0" aria-hidden="true">{item.icon}</span>
                <span>{item.label}</span>
              </NavLink>
            ))}
          </nav>
        </div>

        {/* Footer */}
        <div className="pt-5 mt-5 border-t border-black/[0.06] dark:border-white/[0.08] flex flex-col space-y-1.5">
          <div className="flex items-center gap-2 text-xs font-mono text-[#6e6e73] dark:text-[#a5a9b4]">
            <IndianFlag size="xs" />
            <span className="text-[#1d1d1f] dark:text-[#f5f5f7] font-semibold">Made For Indians - Made By Indians</span>
          </div>
          <span className="text-[11px] text-[#86868b] dark:text-[#7a7f8d] uppercase tracking-wider">
            Team TF-141 · MIT Vishwaprayag University
          </span>
        </div>
      </div>
    </div>
  );
}
